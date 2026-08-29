/* ==========================================================================
   Navbar interactions — SMAN 1 Singaraja
   Handles: scroll shrink, active-link highlight, mobile drawer (accordion),
   touch-friendly dropdowns, magnetic CTA hover + click ripple.
   ========================================================================== */
(() => {
  const navbar = document.querySelector('.navbar');
  if (!navbar) return;

  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------------------------------------------------------------------
     1. Scroll shrink — toggles .scrolled, throttled with rAF
  --------------------------------------------------------------------- */
  const SCROLL_THRESHOLD = 24;
  let ticking = false;

  function updateScrollState() {
    navbar.classList.toggle('scrolled', window.scrollY > SCROLL_THRESHOLD);
    
    // Calculate scroll progress from 0 to 1 over 250px of scroll
    let progress = Math.min(Math.max(window.scrollY / 130, 0), 1);
    navbar.style.setProperty('--scroll-progress', progress);
    
    ticking = false;
  }

  window.addEventListener('scroll', () => {
    if (!ticking) {
      window.requestAnimationFrame(updateScrollState);
      ticking = true;
    }
  }, { passive: true });

  updateScrollState();

  /* ---------------------------------------------------------------------
     2. Active link — matches current path, falls back to body[data-page]
  --------------------------------------------------------------------- */
  function markActiveLinks() {
    const currentPath = window.location.pathname.split('/').pop() || 'index.html';
    const page = document.body.dataset.page;

    document.querySelectorAll('.navbar__links a, .navbar__drawer a').forEach((link) => {
      const href = link.getAttribute('href') || '';
      const linkFile = href.split('/').pop();
      const isMatch = linkFile === currentPath || (page && link.dataset.page === page);
      link.classList.toggle('is-active', Boolean(isMatch));
    });
  }

  markActiveLinks();

  /* ---------------------------------------------------------------------
     3. Touch-friendly dropdowns (desktop) — tap toggles, outside tap closes
  --------------------------------------------------------------------- */
  const dropdowns = document.querySelectorAll('.navbar__links .dropdown, .lang-switcher');
  const dropdownCloseDelay = 350;
  const closeTimers = new Map();

  function scheduleDropdownClose(dropdown) {
    clearTimeout(closeTimers.get(dropdown));
    closeTimers.set(dropdown, setTimeout(() => {
      dropdown.classList.remove('open');
      const trigger = dropdown.querySelector(':scope > .dropbtn, :scope > .navbar__lang, :scope > .switchbtn');
      trigger?.setAttribute('aria-expanded', 'false');
    }, dropdownCloseDelay));
  }

  dropdowns.forEach((dropdown) => {
    const trigger = dropdown.querySelector(':scope > .dropbtn, :scope > .navbar__lang, :scope > .switchbtn');
    if (!trigger) return;

    dropdown.addEventListener('mouseenter', () => clearTimeout(closeTimers.get(dropdown)));
    dropdown.addEventListener('mouseleave', () => {
      if (window.matchMedia('(hover: hover)').matches) scheduleDropdownClose(dropdown);
    });

    trigger.addEventListener('click', (e) => {
      // Only intercept on coarse-pointer / touch devices; mouse users get :hover
      if (window.matchMedia('(hover: hover)').matches) return;
      e.preventDefault();
      const isOpen = dropdown.classList.contains('open');
      dropdowns.forEach((d) => d.classList.remove('open'));
      dropdown.classList.toggle('open', !isOpen);
      trigger.setAttribute('aria-expanded', String(!isOpen));
    });
  });

  document.addEventListener('click', (e) => {
    if (!e.target.closest('.navbar__links .dropdown, .lang-switcher')) {
      dropdowns.forEach((d) => {
        clearTimeout(closeTimers.get(d));
        d.classList.remove('open');
      });
    }
  });

  /* ---------------------------------------------------------------------
     4. Mobile drawer — open/close + accordion sub-menus
  --------------------------------------------------------------------- */
  const menuToggle = document.querySelector('.navbar__menu-toggle');
  const drawer = document.querySelector('.navbar__drawer');

  if (menuToggle && drawer) {
    menuToggle.addEventListener('click', () => {
      const isOpen = drawer.classList.toggle('open');
      menuToggle.classList.toggle('is-open', isOpen);
      menuToggle.setAttribute('aria-expanded', String(isOpen));
      document.body.style.overflow = isOpen ? 'hidden' : '';
    });

    drawer.querySelectorAll('.drawer-toggle').forEach((toggle) => {
      toggle.addEventListener('click', () => {
        const item = toggle.closest('li');
        const wasOpen = item.classList.contains('open');
        item.parentElement.querySelectorAll(':scope > li.open').forEach((li) => li.classList.remove('open'));
        item.classList.toggle('open', !wasOpen);
      });
    });

    // Close drawer when a real link is tapped
    drawer.querySelectorAll('a[href]').forEach((link) => {
      link.addEventListener('click', () => {
        drawer.classList.remove('open');
        menuToggle.classList.remove('is-open');
        menuToggle.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      });
    });

    // Close drawer on Escape
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && drawer.classList.contains('open')) {
        drawer.classList.remove('open');
        menuToggle.classList.remove('is-open');
        menuToggle.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      }
    });
  }

  /* ---------------------------------------------------------------------
     5. Magnetic CTA hover
  --------------------------------------------------------------------- */
  const cta = document.querySelector('.navbar__cta');

  if (cta && !prefersReducedMotion && window.matchMedia('(hover: hover)').matches) {
    const strength = 0.25;

    cta.addEventListener('mousemove', (e) => {
      const rect = cta.getBoundingClientRect();
      const x = (e.clientX - rect.left - rect.width / 2) * strength;
      const y = (e.clientY - rect.top - rect.height / 2) * strength;
      cta.style.transform = `translate(${x}px, ${y}px)`;
    });

    cta.addEventListener('mouseleave', () => {
      cta.style.transform = '';
    });
  }

  /* ---------------------------------------------------------------------
     6. Click ripple on CTA
  --------------------------------------------------------------------- */
  if (cta) {
    cta.addEventListener('click', (e) => {
      if (prefersReducedMotion) return;

      const rect = cta.getBoundingClientRect();
      const ripple = document.createElement('span');
      const size = Math.max(rect.width, rect.height);

      ripple.className = 'ripple';
      ripple.style.width = ripple.style.height = `${size}px`;
      ripple.style.left = `${e.clientX - rect.left - size / 2}px`;
      ripple.style.top = `${e.clientY - rect.top - size / 2}px`;

      cta.appendChild(ripple);
      ripple.addEventListener('animationend', () => ripple.remove());
    });
  }
})();
