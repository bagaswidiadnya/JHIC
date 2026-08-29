import re

with open('pages/tentang-kami/komponen.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. We will append GSAP scripts at the end of the file, just before </body>
gsap_scripts = """
<!-- GSAP & ScrollTrigger for Animations -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/ScrollTrigger.min.js"></script>
<script>
    document.addEventListener('DOMContentLoaded', () => {
        gsap.registerPlugin(ScrollTrigger);

        // Header / Hero Animation
        gsap.from('.hero-komponen-badge', {
            opacity: 0,
            y: 30,
            duration: 0.6,
            ease: 'expo.out'
        });
        
        gsap.from('.hero-komponen h1', {
            opacity: 0,
            y: 40,
            duration: 0.8,
            ease: 'expo.out',
            delay: 0.1
        });
        
        gsap.from('.hero-komponen p', {
            opacity: 0,
            y: 30,
            duration: 0.8,
            ease: 'expo.out',
            delay: 0.2
        });

        // Kepsek Card Animation
        gsap.from('.kepsek-card', {
            scrollTrigger: {
                trigger: '.kepsek-card',
                start: 'top 80%',
                toggleActions: 'play none none none'
            },
            opacity: 0,
            y: 50,
            duration: 0.8,
            ease: 'expo.out'
        });

        // Wakasek Title
        gsap.from('.section-title', {
            scrollTrigger: {
                trigger: '.wakasek-grid',
                start: 'top 85%',
                toggleActions: 'play none none none'
            },
            opacity: 0,
            y: 30,
            duration: 0.6,
            ease: 'expo.out'
        });

        // Wakasek Cards
        gsap.from('.wakasek-card', {
            scrollTrigger: {
                trigger: '.wakasek-grid',
                start: 'top 75%',
                toggleActions: 'play none none none'
            },
            opacity: 0,
            y: 60,
            duration: 0.5,
            stagger: 0.1,
            ease: 'expo.out'
        });

        // Guru Section Title and Filter
        gsap.from('.guru-section h3, .guru-section p.subtitle, .filter-bar', {
            scrollTrigger: {
                trigger: '.guru-section',
                start: 'top 80%',
                toggleActions: 'play none none none'
            },
            opacity: 0,
            y: 40,
            duration: 0.6,
            stagger: 0.1,
            ease: 'expo.out'
        });

        // We only animate the guru-cards that are displayed (block)
        // Note: Using ScrollTrigger with dynamically filtered items requires triggering after layout changes, 
        // but for initial load staggering:
        const initialCards = Array.from(document.querySelectorAll('.guru-card'));
        
        ScrollTrigger.batch(initialCards, {
            onEnter: batch => gsap.fromTo(batch, 
                { opacity: 0, y: 60 }, 
                { opacity: 1, y: 0, stagger: 0.05, duration: 0.5, ease: 'expo.out', overwrite: true }
            ),
            start: "top 85%",
            once: true
        });
    });
</script>
"""

content = content.replace('</body>', gsap_scripts + '\n</body>')

with open('pages/tentang-kami/komponen.html', 'w', encoding='utf-8') as f:
    f.write(content)

