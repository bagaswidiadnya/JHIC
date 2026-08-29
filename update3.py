import re

with open('pages/tentang-kami/komponen.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. CSS for Reveal and Float
css_animations = """
    /* ========================================= */
    /* ANTI-GRAVITY & SMOOTH SCROLL STYLES       */
    /* ========================================= */
    html.lenis { height: auto; }
    .lenis.lenis-smooth { scroll-behavior: auto; }
    .lenis.lenis-smooth [data-lenis-prevent] { overscroll-behavior: contain; }
    .lenis.lenis-stopped { overflow: hidden; }
    .lenis.lenis-scrolling iframe { pointer-events: none; }

    /* Scroll Reveal (Anti-Gravity Slide-Up) */
    .reveal {
        opacity: 0;
        transform: translateY(40px);
        transition: opacity 0.8s cubic-bezier(0.22, 1, 0.36, 1), transform 0.8s cubic-bezier(0.22, 1, 0.36, 1);
        will-change: opacity, transform;
    }
    .reveal.active {
        opacity: 1;
        transform: translateY(0);
    }

    /* Continuous Floating Effect */
    @keyframes antiGravityFloat {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-15px); }
    }
    .float-item {
        animation: antiGravityFloat 4.5s ease-in-out infinite;
    }
    .float-item-delayed {
        animation: antiGravityFloat 5s ease-in-out infinite 1s;
    }
"""

content = content.replace('</style>', css_animations + '</style>')

# 2. Add classes to HTML elements for Reveal and Float
content = content.replace('<section class="section-wrapper">', '<section class="section-wrapper reveal">')
content = content.replace('<section class="section-wrapper guru-section">', '<section class="section-wrapper guru-section reveal">')
content = content.replace('class="kepsek-img"', 'class="kepsek-img float-item"')


# 3. Add JS for Lenis and Intersection Observer
js_code = """
<!-- Lenis Smooth Scroll -->
<script src="https://unpkg.com/@studio-freight/lenis@1.0.42/dist/lenis.min.js"></script>
<script>
    document.addEventListener('DOMContentLoaded', () => {
        // 1. Initialize Lenis Smooth Scrolling
        const lenis = new Lenis({
            duration: 1.2,
            easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)), 
            direction: 'vertical',
            gestureDirection: 'vertical',
            smooth: true,
            mouseMultiplier: 1,
            smoothTouch: false,
            touchMultiplier: 2,
        });

        function raf(time) {
            lenis.raf(time);
            requestAnimationFrame(raf);
        }
        requestAnimationFrame(raf);

        // 2. Setup Stagger Effects for Grids
        const setupStagger = (gridSelector, cardSelector) => {
            const grid = document.querySelector(gridSelector);
            if(grid) {
                const cards = grid.querySelectorAll(cardSelector);
                cards.forEach((card, index) => {
                    card.classList.add('reveal');
                    // Add staggered delay: 0.1s up to maximum
                    const delay = (index % 10) * 0.1;
                    card.style.transitionDelay = `${delay}s`;
                });
            }
        };
        
        setupStagger('.wakasek-grid', '.wakasek-card');
        setupStagger('.guru-grid', '.guru-card');

        // 3. Intersection Observer for Anti-Gravity Slide-Up (Reveal)
        const observerOptions = {
            root: null,
            rootMargin: '0px',
            threshold: 0.15
        };

        const revealObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('active');
                    observer.unobserve(entry.target); // Reveal only once
                }
            });
        }, observerOptions);

        // A timeout ensures dynamically added classes (like in cards) are caught if queried after
        setTimeout(() => {
            const revealElements = document.querySelectorAll('.reveal');
            revealElements.forEach(el => revealObserver.observe(el));
        }, 100);
    });
</script>
"""

content = content.replace('</body>', js_code + '\n</body>')

with open('pages/tentang-kami/komponen.html', 'w', encoding='utf-8') as f:
    f.write(content)

