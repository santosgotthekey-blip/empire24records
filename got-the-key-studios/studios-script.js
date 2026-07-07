document.addEventListener('DOMContentLoaded', function () {
    const header = document.querySelector('.studios-header');
    const toggle = document.querySelector('.studios-nav-toggle');
    const menu = document.getElementById('studios-nav-menu');
    const menuLinks = menu ? Array.from(menu.querySelectorAll('a[href^="#"]')) : [];
    const year = document.getElementById('current-year');

    if (year) {
        year.textContent = new Date().getFullYear();
    }

    function setMenu(open) {
        if (!toggle || !menu) return;

        menu.classList.toggle('is-open', open);
        toggle.setAttribute('aria-expanded', String(open));
        toggle.setAttribute('aria-label', open ? 'Chiudi menu' : 'Apri menu');

        const icon = toggle.querySelector('i');
        if (icon) {
            icon.classList.toggle('fa-bars', !open);
            icon.classList.toggle('fa-xmark', open);
        }
    }

    toggle?.addEventListener('click', function () {
        setMenu(toggle.getAttribute('aria-expanded') !== 'true');
    });

    menuLinks.forEach(function (link) {
        link.addEventListener('click', function () {
            setMenu(false);
        });
    });

    document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && toggle?.getAttribute('aria-expanded') === 'true') {
            setMenu(false);
            toggle.focus();
        }
    });

    window.addEventListener('resize', function () {
        if (window.innerWidth > 980) setMenu(false);
    });

    let scrollScheduled = false;
    window.addEventListener('scroll', function () {
        if (scrollScheduled) return;

        scrollScheduled = true;
        window.requestAnimationFrame(function () {
            header?.classList.toggle('is-scrolled', window.scrollY > 20);
            scrollScheduled = false;
        });
    }, { passive: true });

    const sections = menuLinks
        .map(function (link) {
            const target = document.querySelector(link.getAttribute('href'));
            return target ? { link: link, target: target } : null;
        })
        .filter(Boolean);

    if ('IntersectionObserver' in window && sections.length) {
        const observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (!entry.isIntersecting) return;

                sections.forEach(function (item) {
                    item.link.classList.toggle('is-active', item.target === entry.target);
                });
            });
        }, {
            rootMargin: '-30% 0px -60% 0px',
            threshold: 0
        });

        sections.forEach(function (item) {
            observer.observe(item.target);
        });
    }
});
