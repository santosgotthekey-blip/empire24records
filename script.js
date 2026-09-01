// ============================================
// Empire24Records - Interactive JavaScript
// ============================================

document.addEventListener('DOMContentLoaded', function() {
    
    // ============================================
    // Loading Screen
    // ============================================
    const loader = document.getElementById('loader');
    
    window.addEventListener('load', function() {
        setTimeout(() => {
            loader?.classList.add('hidden');
        }, 1500);
    });
    
    setTimeout(() => {
        loader?.classList.add('hidden');
    }, 3000);
    
    // ============================================
    // Custom Cursor
    // ============================================
    const cursor = document.getElementById('cursor');
    const cursorDot = document.getElementById('cursorDot');
    
    if (cursor && cursorDot && window.matchMedia('(hover: hover)').matches) {
        document.addEventListener('mousemove', function(e) {
            cursor.style.left = e.clientX + 'px';
            cursor.style.top = e.clientY + 'px';
            cursorDot.style.left = e.clientX + 'px';
            cursorDot.style.top = e.clientY + 'px';
        });
        
        const interactiveElements = document.querySelectorAll('a, button, .beat-card, .service-card, .artist-card');
        interactiveElements.forEach(el => {
            el.addEventListener('mouseenter', () => cursor.classList.add('active'));
            el.addEventListener('mouseleave', () => cursor.classList.remove('active'));
        });
    }
    
    // ============================================
    // Navigation
    // ============================================
    const navbar = document.getElementById('navbar');
    const navToggle = document.getElementById('navToggle');
    const navMenu = document.getElementById('navMenu');
    const navClose = document.getElementById('navClose');
    const navLinks = document.querySelectorAll('.nav-link');

    function setMobileMenu(open) {
        if (!navToggle || !navMenu) return;

        navToggle.classList.toggle('active', open);
        navMenu.classList.toggle('active', open);
        navToggle.setAttribute('aria-expanded', String(open));
        navToggle.setAttribute('aria-label', open ? 'Chiudi menu' : 'Apri menu');
        document.body.style.overflow = open ? 'hidden' : '';
    }
    
    function handleScroll() {
        if (window.scrollY > 100) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
        
        const backToTop = document.getElementById('backToTop');
        if (!backToTop) return;

        if (window.scrollY > 500) {
            backToTop.classList.add('visible');
        } else {
            backToTop.classList.remove('visible');
        }
        
        updateActiveNavLink();
    }
    
    window.addEventListener('scroll', handleScroll);
    
    if (navToggle && navMenu) {
        navToggle.addEventListener('click', function() {
            setMobileMenu(!navMenu.classList.contains('active'));
        });
    }

    if (navClose && navMenu && navToggle) {
        navClose.addEventListener('click', function() {
            setMobileMenu(false);
            navToggle.focus();
        });
    }
    
    navLinks.forEach(link => {
        link.addEventListener('click', function() {
            setMobileMenu(false);
        });
    });
    
    document.addEventListener('click', function(e) {
        if (!navToggle || !navMenu) return;
        if (!navToggle.contains(e.target) && !navMenu.contains(e.target)) {
            setMobileMenu(false);
        }
    });

    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape' && navMenu?.classList.contains('active')) {
            setMobileMenu(false);
            navToggle?.focus();
        }
    });
    
    function updateActiveNavLink() {
        const sections = document.querySelectorAll('section[id]');
        const scrollPosition = window.scrollY + 200;
        
        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.offsetHeight;
            const sectionId = section.getAttribute('id');
            
            if (scrollPosition >= sectionTop && scrollPosition < sectionTop + sectionHeight) {
                navLinks.forEach(link => {
                    link.classList.remove('active');
                    if (link.getAttribute('href') === `#${sectionId}`) {
                        link.classList.add('active');
                    }
                });
            }
        });
    }
    
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const targetElement = document.querySelector(this.getAttribute('href'));
            if (targetElement) {
                window.scrollTo({
                    top: targetElement.offsetTop - 80,
                    behavior: 'smooth'
                });
            }
        });
    });
    
    const backToTop = document.getElementById('backToTop');
    backToTop?.addEventListener('click', function() {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });
    
    // ============================================
    // Beat Filters
    // ============================================
    const beatFilters = document.querySelectorAll('.beat-filter');
    const beatCards = document.querySelectorAll('.beat-card');
    
    beatFilters.forEach(filter => {
        filter.addEventListener('click', function() {
            const filterValue = this.getAttribute('data-filter');
            beatFilters.forEach(f => f.classList.remove('active'));
            this.classList.add('active');
            
            beatCards.forEach(card => {
                const genre = card.getAttribute('data-genre');
                if (filterValue === 'all' || genre === filterValue) {
                    card.style.display = 'block';
                    card.style.animation = 'fadeIn 0.5s ease';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    });
    
    // ============================================
    // Audio Player - Fixed overlapping audio
    // ============================================
    let currentAudio = null;
    let currentBtnEl = null;
    let audioErrorHandled = false;
    
    function stopAllAudio() {
        if (currentAudio) {
            currentAudio.pause();
            currentAudio.src = '';
            currentAudio = null;
        }
        if (currentBtnEl) {
            const icon = currentBtnEl.querySelector('i');
            if (icon) {
                icon.classList.remove('fa-pause');
                icon.classList.add('fa-play');
            }
            currentBtnEl.style.background = '';
        }
        audioErrorHandled = false;
    }
    
    const beatPlayButtons = document.querySelectorAll('.btn-beat-play');
    
    beatPlayButtons.forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.stopPropagation();
            const card = this.closest('.beat-card');
            if (!card) return;
            const audioFolder = card.getAttribute('data-audio');
            const icon = this.querySelector('i');
            
            // If clicking same button that's currently playing, stop it
            if (currentBtnEl === this && currentAudio && !currentAudio.paused) {
                stopAllAudio();
                return;
            }
            
            // Forcefully stop any currently playing audio
            stopAllAudio();
            
            if (!audioFolder) {
                showNotification('error', 'Audio non disponibile per questo beat.');
                return;
            }
            
            const possibleFiles = [
                audioFolder + 'bellla guitar piano.mp3',
                audioFolder + 'beat.mp3',
                audioFolder + 'audio.mp3',
                audioFolder + 'track.mp3',
                audioFolder + 'preview.mp3',
                audioFolder + 'song.mp3',
            ];
            
            let fileIndex = 0;
            currentBtnEl = this;
            
            function tryLoadFile() {
                if (audioErrorHandled) return;
                
                if (fileIndex >= possibleFiles.length) {
                    showNotification('error', 'Aggiungi un file .mp3 nella cartella ' + audioFolder + ' (nomi accettati: beat.mp3, audio.mp3, track.mp3, preview.mp3, song.mp3, bellla guitar piano.mp3)');
                    icon?.classList.remove('fa-pause');
                    icon?.classList.add('fa-play');
                    btn.style.background = '';
                    currentAudio = null;
                    currentBtnEl = null;
                    audioErrorHandled = true;
                    return;
                }
                
                audioErrorHandled = false;
                currentAudio = new Audio(possibleFiles[fileIndex]);
                
                // Clone audio to remove existing listeners
                const freshAudio = currentAudio.cloneNode();
                
                const onPlay = () => {
                    icon.classList.remove('fa-play');
                    icon.classList.add('fa-pause');
                    btn.style.background = 'var(--neon-purple)';
                };
                
                const onEnded = () => {
                    stopAllAudio();
                };
                
                const onError = () => {
                    fileIndex++;
                    audioErrorHandled = true;
                    stopAllAudio();
                    // Small delay then try next file
                    setTimeout(() => {
                        if (currentBtnEl === btn) {
                            tryLoadFile();
                        }
                    }, 100);
                };
                
                freshAudio.addEventListener('play', onPlay, { once: true });
                freshAudio.addEventListener('ended', onEnded, { once: true });
                freshAudio.addEventListener('error', onError, { once: true });
                
                currentAudio = freshAudio;
                
                const playPromise = freshAudio.play();
                if (playPromise !== undefined) {
                    playPromise.catch(() => {
                        onError();
                    });
                }
            }
            
            tryLoadFile();
        });
    });
    
    // ============================================
    // Beat Buy Buttons
    // ============================================
    const beatBuyButtons = document.querySelectorAll('.btn-beat-buy');
    
    beatBuyButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            const card = this.closest('.beat-card');
            if (!card) return;
            const beatName = card.querySelector('h4')?.textContent || 'beat';
            
            const contactSection = document.getElementById('contact');
            if (contactSection) {
                contactSection.scrollIntoView({ behavior: 'smooth' });
                setTimeout(() => {
                    const subjectSelect = document.getElementById('subject');
                    if (subjectSelect) subjectSelect.value = 'beat';
                    const messageTextarea = document.getElementById('message');
                    if (messageTextarea) {
                        messageTextarea.value = `Ciao! Sono interessato al beat "${beatName}". Vorrei maggiori informazioni sull'acquisto.`;
                    }
                }, 800);
            }
        });
    });
    
    // ============================================
    // Contact Form
    // ============================================
    const contactForm = document.getElementById('contactForm');
    
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const data = Object.fromEntries(formData);
            
            if (!data.name || !data.email || !data.message) {
                showNotification('error', 'Per favore, compila tutti i campi obbligatori.');
                return;
            }
            
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!emailRegex.test(data.email)) {
                showNotification('error', 'Per favore, inserisci un indirizzo email valido.');
                return;
            }
            
            const formAction = this.getAttribute('action');
            if (!formAction) {
                showNotification('error', 'Modulo non configurato.');
                return;
            }
            
            const submitBtn = this.querySelector('button[type="submit"]');
            const originalText = submitBtn.innerHTML;
            submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Invio in corso...';
            submitBtn.disabled = true;
            
            fetch(formAction, {
                method: 'POST',
                body: formData,
                headers: { 'Accept': 'application/json' }
            })
            .then(response => {
                if (response.ok) {
                    submitBtn.innerHTML = '<i class="fas fa-check"></i> Messaggio Inviato!';
                    submitBtn.style.background = 'var(--neon-green)';
                    showNotification('success', 'Grazie per averci contattato!');
                    this.reset();
                    setTimeout(() => {
                        submitBtn.innerHTML = originalText;
                        submitBtn.style.background = '';
                        submitBtn.disabled = false;
                    }, 3000);
                } else {
                    showNotification('error', 'Errore nell\'invio.');
                    submitBtn.innerHTML = originalText;
                    submitBtn.disabled = false;
                }
            })
            .catch(error => {
                showNotification('error', 'Errore di connessione.');
                submitBtn.innerHTML = originalText;
                submitBtn.disabled = false;
            });
        });
    }
    
    // ============================================
    // Notification System
    // ============================================
    function showNotification(type, message) {
        const existing = document.querySelector('.notification');
        if (existing) existing.remove();
        
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.innerHTML = `
            <div class="notification-content">
                <i class="fas fa-${type === 'success' ? 'check-circle' : 'exclamation-circle'}"></i>
                <p>${message}</p>
                <button class="notification-close"><i class="fas fa-times"></i></button>
            </div>
        `;
        
        notification.style.cssText = `
            position: fixed; top: 100px; right: 20px; z-index: 10000;
            background: ${type === 'success' ? 'var(--neon-green)' : '#f44336'};
            color: ${type === 'success' ? 'var(--black)' : 'white'};
            padding: 15px 25px; border-radius: 10px; max-width: 400px;
            animation: slideIn 0.3s ease;
        `;
        
        if (!document.getElementById('notification-styles')) {
            const style = document.createElement('style');
            style.id = 'notification-styles';
            style.textContent = `
                @keyframes slideIn { from { transform: translateX(100%); opacity: 0; } to { transform: translateX(0); opacity: 1; } }
                @keyframes slideOut { from { transform: translateX(0); opacity: 1; } to { transform: translateX(100%); opacity: 0; } }
                .notification-content { display: flex; align-items: center; gap: 10px; }
                .notification-content i { font-size: 1.5rem; }
                .notification-content p { flex: 1; margin: 0; }
                .notification-close { background: none; border: none; cursor: pointer; font-size: 1rem; padding: 5px; color: inherit; }
            `;
            document.head.appendChild(style);
        }
        
        document.body.appendChild(notification);
        
        notification.querySelector('.notification-close').addEventListener('click', () => {
            notification.style.animation = 'slideOut 0.3s ease';
            setTimeout(() => notification.remove(), 300);
        });
        
        setTimeout(() => {
            if (notification.parentNode) {
                notification.style.animation = 'slideOut 0.3s ease';
                setTimeout(() => notification.remove(), 300);
            }
        }, 5000);
    }
    
    // ============================================
    // Scroll Animations
    // ============================================
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-in');
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });
    
    document.querySelectorAll('.beat-card, .service-card, .artist-card, .value-item').forEach((el, index) => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(30px)';
        el.style.transition = `opacity 0.6s ease ${index * 0.1}s, transform 0.6s ease ${index * 0.1}s`;
        observer.observe(el);
    });
    
    const animationStyle = document.createElement('style');
    animationStyle.textContent = `
        .animate-in { opacity: 1 !important; transform: translateY(0) !important; }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
    `;
    document.head.appendChild(animationStyle);
    
    console.log('%c👑 EMPIRE24RECORDS', 'font-size: 24px; font-weight: bold; color: #9B59B6; background: #000; padding: 10px;');
    console.log('%cIndependent Sound. Empire Mindset.', 'font-size: 14px; color: #39FF14;');
});
