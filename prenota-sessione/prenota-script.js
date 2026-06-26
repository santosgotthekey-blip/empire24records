// ============================================
// Empire24Records — Booking Page
// /prenota-sessione/prenota-script.js
// ============================================

document.addEventListener('DOMContentLoaded', function () {

    const state = {
        selectedStudio: null,
        selectedService: null,
        selectedDate: null,
        selectedTime: null,
        mailtoUrl: '',
        currentMonth: new Date().getMonth(),
        currentYear:  new Date().getFullYear(),
    };

    const monthNames = ['Gennaio','Febbraio','Marzo','Aprile','Maggio','Giugno',
                        'Luglio','Agosto','Settembre','Ottobre','Novembre','Dicembre'];

    // ── Custom cursor (shared from homepage) ──
    const cursor    = document.getElementById('cursor');
    const cursorDot = document.getElementById('cursorDot');

    if (window.matchMedia('(hover: hover)').matches) {
        document.addEventListener('mousemove', function (e) {
            cursor.style.left    = e.clientX + 'px';
            cursor.style.top     = e.clientY + 'px';
            cursorDot.style.left = e.clientX + 'px';
            cursorDot.style.top  = e.clientY + 'px';
        });

        document.querySelectorAll('a,button,.studio-card,.slot-btn,.faq-item,.cal-day').forEach(el => {
            el.addEventListener('mouseenter', () => cursor.classList.add('active'));
            el.addEventListener('mouseleave', () => cursor.classList.remove('active'));
        });
    }

    // ── Loading screen ──
    const loader = document.getElementById('loader');
    window.addEventListener('load', () => setTimeout(() => loader.classList.add('hidden'), 1200));
    setTimeout(() => loader.classList.add('hidden'), 2500);

    // ── Navigation ──
    const navbar    = document.getElementById('navbar');
    const navToggle = document.getElementById('navToggle');
    const navMenu   = document.getElementById('navMenu');
    const navClose  = document.getElementById('navClose');

    window.addEventListener('scroll', function () {
        navbar.classList.toggle('scrolled', window.scrollY > 100);

        const btt = document.getElementById('backToTop');
        if (btt) btt.classList.toggle('visible', window.scrollY > 500);
    });

    if (navToggle && navMenu) {
        navToggle.addEventListener('click', function () {
            this.classList.toggle('active');
            navMenu.classList.toggle('active');
            document.body.style.overflow = navMenu.classList.contains('active') ? 'hidden' : '';
        });
    }

    if (navClose && navMenu) {
        navClose.addEventListener('click', function () {
            navMenu.classList.remove('active');
            navToggle.classList.remove('active');
            document.body.style.overflow = '';
        });
    }

    document.getElementById('backToTop')?.addEventListener('click', function () {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });

    // ── Simulated booked slots ──
    function generateBookedSlots(year, month) {
        const booked  = [];
        const seeded  = seededRNG(year * 100 + month);

        for (let w = 0; w < 36; w++) {
            const day  = seeded() * 26 + 1 | 0;
            const hour = seeded() < 0.6 ? 10 + (seeded() * 12 | 0) : 14 + (seeded() * 6 | 0);
            if (hour < 10 || hour > 23) continue;
            const slotMin    = (seeded() < 0.5) ? 0 : 30;
            const timeStr    = (hour < 10 ? '0' : '') + hour + ':' + (slotMin === 0 ? '00' : '30');
            const d          = new Date(year, month, day);
            const dow        = d.getDay();
            if (dow === 0) continue;
            if (dow === 6 && hour < 12) continue;
            const key = year + '-' + pad(month+1) + '-' + pad(day) + '-' + timeStr;
            if (!booked.includes(key)) booked.push(key);
        }
        return booked;
    }

    function seededRNG(seed) {
        let s = seed;
        return function () { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
    }

    function pad(n) { return n < 10 ? '0' + n : '' + n; }

    let bookedSlots = generateBookedSlots(state.currentYear, state.currentMonth);

    // ── Calendar rendering ──
    function renderCalendar() {
        const daysEl = document.getElementById('calendarDays');
        const monthEl = document.getElementById('calMonth');
        if (!daysEl || !monthEl) return;

        monthEl.textContent = monthNames[state.currentMonth] + ' ' + state.currentYear;
        daysEl.innerHTML = '';
        bookedSlots = generateBookedSlots(state.currentYear, state.currentMonth);

        const today = new Date(); today.setHours(0,0,0,0);
        const firstDay  = new Date(state.currentYear, state.currentMonth, 1);
        const startDay  = firstDay.getDay() - 1;
        const adjStart  = startDay < 0 ? 6 : startDay;
        const daysInMonth = new Date(state.currentYear, state.currentMonth + 1, 0).getDate();

        for (let i = 0; i < adjStart; i++) {
            daysEl.appendChild(makeEmptyDay());
        }

        for (let d = 1; d <= daysInMonth; d++) {
            const date = new Date(state.currentYear, state.currentMonth, d);
            date.setHours(0,0,0,0);
            const dow     = date.getDay();
            const isPast  = date < today;
            const isSunday = dow === 0;
            const dateStr = state.currentYear + '-' + pad(state.currentMonth+1) + '-' + pad(d);

            const dayEl = document.createElement('div');
            dayEl.className = 'cal-day';
            dayEl.textContent = d;

            if (isPast || isSunday) {
                dayEl.classList.add(isSunday ? 'sunday' : 'past');
            } else {
                dayEl.classList.add('available');
                dayEl.addEventListener('click', function () {
                    selectDate(d, dateStr, dayEl);
                });
            }

            daysEl.appendChild(dayEl);
        }
    }

    function makeEmptyDay() {
        const el        = document.createElement('div');
        el.className    = 'cal-day empty';
        return el;
    }

    document.getElementById('calPrev')?.addEventListener('click', function () {
        state.currentMonth--;
        if (state.currentMonth < 0) { state.currentMonth = 11; state.currentYear--; }
        renderCalendar();
    });

    document.getElementById('calNext')?.addEventListener('click', function () {
        state.currentMonth++;
        if (state.currentMonth > 11) { state.currentMonth = 0; state.currentYear++; }
        renderCalendar();
    });

    // ── Date selection ──
    function selectDate(day, dateStr, el) {
        document.querySelectorAll('.cal-day.selected').forEach(c => c.classList.remove('selected'));
        el.classList.add('selected');
        state.selectedDate = dateStr;
        state.selectedTime = null;

        const formatted =
            day + ' ' + monthNames[state.currentMonth] + ' ' + state.currentYear;

        document.getElementById('summary-date').textContent         = formatted;
        document.getElementById('sum-date-v').textContent           = formatted;

        const rd = document.getElementById('summary-date').parentElement.querySelector('.readonly-display');
        rd.textContent  = formatted;
        rd.classList.add('filled');

        document.getElementById('summary-time').textContent = 'Non ancora selezionata';
        document.getElementById('sum-time-v').textContent = '—';
        const timeDisp = document.getElementById('summary-time').parentElement.querySelector('.readonly-display');
        timeDisp.textContent = 'Non ancora selezionata';
        timeDisp.classList.remove('filled');

        renderTimeSlots(dateStr);

        document.getElementById('time-slots-wrapper')?.scrollIntoView({
            behavior : 'smooth',
            block    : 'nearest'
        });
    }

    // ── Time-slot rendering ──
    function renderTimeSlots(dateStr) {
        const wrapper = document.getElementById('time-slots-wrapper');
        const container = document.getElementById('time-slots');
        if (!wrapper || !container) return;

        wrapper.style.display = 'block';
        container.innerHTML = '';

        const dow    = new Date(dateStr).getDay();
        let minH, maxH;

        if      (dow === 0) { return; }
        else if (dow === 6) { minH = 12; maxH = 17; }
        else                { minH = 10; maxH = 23; }

        for (let h = minH; h <= maxH; h++) {
            for (const m of [0, 30]) {
                const timeStr = pad(h) + ':' + (m === 0 ? '00' : '30');
                const key     = dateStr + '-' + timeStr;
                const isBooked = bookedSlots.includes(key);

                const btn = document.createElement('button');
                btn.className = 'slot-btn';
                btn.textContent = timeStr;

                if (isBooked) {
                    btn.classList.add('booked');
                    btn.innerHTML     = '<span class="slot-lock"><i class="fas fa-lock"></i></span>Occupato';
                    btn.disabled      = true;
                } else {
                    btn.addEventListener('click', function () { selectTime(timeStr, btn); });
                }

                container.appendChild(btn);
            }
        }
    }

    function selectTime(time, el) {
        document.querySelectorAll('.slot-btn.selected').forEach(s => s.classList.remove('selected'));
        el.classList.add('selected');
        state.selectedTime = time;

        document.getElementById('summary-time').textContent = formatTime(time);
        document.getElementById('sum-time-v').textContent   = formatTime(time);

        const disp = document.getElementById('summary-time').parentElement.querySelector('.readonly-display');
        disp.textContent = formatTime(time);
        disp.classList.add('filled');
    }

    function formatTime(t) {
        const [h, m] = t.split(':').map(Number);
        return pad(h) + ':' + pad(m);
    }

    // ── Studio selection ──
    window.selectStudio = function (studio) {
        state.selectedStudio = studio;

        document.querySelectorAll('.studio-card').forEach(c => {
            const isSelected = c.getAttribute('data-studio') === studio;
            c.classList.toggle('selected', isSelected);
            c.setAttribute('aria-pressed', isSelected ? 'true' : 'false');
        });

        const name = studio === 'SP' ? 'Studio SP' : 'Studio PSG';
        document.getElementById('summary-studio').textContent = name;
        document.getElementById('sum-studio-v').textContent   = name;

        const rd = document.getElementById('summary-studio').parentElement.querySelector('.readonly-display');
        rd.textContent  = name;
        rd.classList.add('filled');

        document.getElementById('service-selection').scrollIntoView({
            behavior : 'smooth',
            block    : 'start'
        });
    };

    document.querySelectorAll('.studio-card').forEach(card => {
        card.addEventListener('click', function () {
            window.selectStudio(this.getAttribute('data-studio'));
        });

        card.addEventListener('keydown', function (e) {
            if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                window.selectStudio(this.getAttribute('data-studio'));
            }
        });
    });

    // ── Service selection ──
    window.selectService = function () {
        const select = document.getElementById('service-select');
        const opt    = select.selectedOptions[0];
        if (!opt || !opt.value) return;

        state.selectedService =  select.value;
        state.servicePrice    =  opt.getAttribute('data-price')  || '';
        state.serviceDuration =  opt.getAttribute('data-duration') || '';

        const name = opt.text.split(' \u2014 ')[0];
        const priceRaw = state.servicePrice;
        const priceLabel = (priceRaw.startsWith('da') || priceRaw.startsWith('Da'))
                         ? priceRaw + '\u20ac'
                         : priceRaw + '\u20ac';

        const infoEl = document.getElementById('service-info');
        infoEl.style.display = 'block';

        document.getElementById('detail-name').textContent    = name;
        document.getElementById('detail-price').textContent   = priceLabel;
        document.getElementById('detail-duration').textContent = state.serviceDuration;

        document.getElementById('summary-service').textContent  = name;
        document.getElementById('sum-service-v').textContent    = name;
        const sd = document.getElementById('summary-service').parentElement.querySelector('.readonly-display');
        sd.textContent  = name;
        sd.classList.add('filled');

        document.getElementById('summary-price').textContent = priceLabel;
        document.getElementById('sum-price-v').textContent   = priceLabel;

        setTimeout(() => {
            document.getElementById('calendar-wrapper').scrollIntoView({
                behavior : 'smooth',
                block    : 'start'
            });
        }, 300);
    };

    // ── Form validation ──
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    const phoneRegex = /^[\d\s\+\-\(\)]{7,}$/;

    function showError(field, msg) {
        field.classList.add('error');
        const errEl = document.getElementById(field.id + '-error');
        if (errEl) { errEl.textContent = msg; errEl.classList.add('visible'); }
        return false;
    }

    function clearError(field) {
        field.classList.remove('error');
        const errEl = document.getElementById(field.id + '-error');
        if (errEl) { errEl.classList.remove('visible'); errEl.textContent = ''; }
        return true;
    }

    document.getElementById('artistName')?.addEventListener('blur', function () {
        this.value.trim() ? clearError(this) : showError(this, 'Campo obbligatorio');
    });
    document.getElementById('fullName')?.addEventListener('blur', function () {
        this.value.trim() ? clearError(this) : showError(this, 'Campo obbligatorio');
    });
    document.getElementById('phone')?.addEventListener('blur', function () {
        phoneRegex.test(this.value.trim()) ? clearError(this) : showError(this, 'Inserisci un numero valido');
    });
    document.getElementById('email')?.addEventListener('blur', function () {
        emailRegex.test(this.value.trim()) ? clearError(this) : showError(this, 'Inserisci un email valida');
    });

    // ── Booking request ──
    window.confirmBooking = function () {
        // Step &amp; selection checks
        if (!state.selectedStudio)  return scrollToError('Seleziona uno studio prima di inviare la richiesta.', 'studio-selection');
        if (!state.selectedService) return scrollToError('Seleziona un servizio.', 'service-selection');
        if (!state.selectedDate)    return scrollToError('Seleziona una data.', 'calendar-wrapper');
        if (!state.selectedTime)    return scrollToError('Seleziona un orario.', 'time-slots-wrapper');

        const artist  = document.getElementById('artistName');
        const fulln   = document.getElementById('fullName');
        const phone   = document.getElementById('phone');
        const email   = document.getElementById('email');

        let ok = true;
        if (!artist.value.trim())  { ok = false; showError(artist,  'Campo obbligatorio'); }
        else clearError(artist);
        if (!fulln.value.trim())   { ok = false; showError(fulln,   'Campo obbligatorio'); }
        else clearError(fulln);
        if (!phoneRegex.test(phone.value.trim()))  { ok = false; showError(phone,  'Numero non valido'); }
        else clearError(phone);
        if (!emailRegex.test(email.value.trim()))  { ok = false; showError(email,  'Email non valida'); }
        else clearError(email);

        if (!ok) return scrollToError('Compila tutti i campi obbligatori.', 'form-wrapper');

        // Build mailto request. The user still needs to send the email from their device.
        const serviceOpt  = document.getElementById('service-select').selectedOptions[0];
        const serviceName = serviceOpt.text.split(' \u2014 ')[0];
        const priceRaw    = serviceOpt.getAttribute('data-price')  || '';
        const priceNum    = priceRaw.replace(/[^0-9]/g, '');
        const isRange     = priceRaw.startsWith('da') || priceRaw.startsWith('Da');
        const priceLabel  = (isRange ? 'da ' : '') + priceNum + '\u20ac';

        const s = state.selectedStudio === 'SP' ? 'Studio SP' : 'Studio PSG';

        document.getElementById('modal-studio').textContent  = s;
        document.getElementById('modal-service').textContent = serviceName;
        document.getElementById('modal-date').textContent    = state.selectedDate;
        document.getElementById('modal-time').textContent    = formatTime(state.selectedTime);
        document.getElementById('modal-artist').textContent  = artist.value.trim();

        const subject = encodeURIComponent('Nuova richiesta di prenotazione sessione - Empire24Records');
        const body = encodeURIComponent(
            'Nuova richiesta di prenotazione:\n\n' +
            'Nome artista: '  + artist.value.trim() + '\n' +
            'Nome e cognome: ' + fulln.value.trim()  + '\n' +
            'Telefono / WhatsApp: ' + phone.value.trim() + '\n' +
            'Email: ' + email.value.trim() + '\n\n' +
            'Studio scelto: ' + s + '\n' +
            'Servizio scelto: ' + serviceName + '\n' +
            'Data: ' + state.selectedDate + '\n' +
            'Ora: ' + formatTime(state.selectedTime) + '\n' +
            'Durata: ' + (document.getElementById('duration')?.value || '—') + '\n' +
            'Prezzo indicativo: ' + priceLabel + '\n\n' +
            'Link Spotify: '     + (document.getElementById('spotifyLink').value.trim()  || '—') + '\n' +
            'Link Instagram: '   + (document.getElementById('instagram').value.trim()   || '—') + '\n' +
            'Link YouTube/SoundCloud: ' + (document.getElementById('youtubeLink').value.trim() || '—') + '\n\n' +
            'Note sul progetto:\n' + (document.getElementById('projectNotes').value.trim() || '—') + '\n' +
            (document.getElementById('promoCode').value.trim()
                ? '\nCodice promo: ' + document.getElementById('promoCode').value.trim() + '\n' : '') +
            '\nStato richiesta:\nIn attesa di conferma da parte dello studio.\n\n' +
            'Nota:\nLa sessione sarà confermata solo dopo la risposta dello studio.'
        );

        state.mailtoUrl = 'mailto:empire24records@gmail.com?subject=' + subject + '&body=' + body;
        window.location.href = state.mailtoUrl;

        setTimeout(() => {
            document.getElementById('modalOverlay')?.classList.add('visible');
        }, 500);
    };

    document.getElementById('confirm-booking')?.addEventListener('click', window.confirmBooking);

    function scrollToError(msg, id) {
        const el = document.getElementById(id);
        if (el) {
            el.scrollIntoView({ behavior: 'smooth', block: 'center' });
            el.style.boxShadow = '0 0 0 3px rgba(255,85,85,0.3)';
            setTimeout(() => { el.style.boxShadow = ''; }, 2500);
        }
    }

    // ── Modal ──
    window.newBooking = function () {
        resetAll();
        document.getElementById('modalOverlay')?.classList.remove('visible');
        window.scrollTo({ top: 0, behavior: 'smooth' });
    };

    document.getElementById('newBookingBtn')?.addEventListener('click', window.newBooking);

    document.getElementById('modalOverlay')?.addEventListener('click', function (e) {
        if (e.target === this) this.classList.remove('visible');
    });

    function resetAll() {
        state.selectedStudio  = null;
        state.selectedService = null;
        state.selectedDate    = null;
        state.selectedTime    = null;
        state.mailtoUrl       = '';

        document.querySelectorAll('.studio-card').forEach(c => {
            c.classList.remove('selected');
            c.setAttribute('aria-pressed', 'false');
        });
        document.getElementById('service-select').value       = '';
        document.getElementById('service-info').style.display = 'none';
        document.getElementById('time-slots-wrapper').style.display = 'none';
        document.getElementById('time-slots').innerHTML       = '';
        document.getElementById('bookingForm').reset();

        document.querySelectorAll('.cal-day.selected').forEach(c => c.classList.remove('selected'));

        ['studio','service','date','time','price'].forEach(k => {
            const el = document.getElementById('summary-' + k);
            if (el) el.textContent = '\u2014';
        });

        ['studio','service','date','time'].forEach(k => {
            const rd = document.getElementById('summary-' + k)?.parentElement?.querySelector('.readonly-display');
            if (rd) { rd.textContent = 'Non ancora selezionato'; rd.classList.remove('filled'); }
        });

        document.getElementById('modalOverlay')?.classList.remove('visible');
    }

    // ── Scroll animations ──
    const animObs = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-in');
                animObs.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll('.studio-card, .faq-item').forEach(el => animObs.observe(el));

    // ── Initial render ──
    renderCalendar();
});
