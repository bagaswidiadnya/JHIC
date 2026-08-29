import re
import json

with open('pages/tentang-kami/komponen.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update CSS
css_addition = """
    .custom-select {
        position: relative;
        background: white;
        border: 1px solid #ddd;
        border-radius: 8px;
        font-size: 14px;
        font-family: inherit;
        color: #333;
        width: 200px;
        user-select: none;
    }
    .custom-select-trigger {
        padding: 8px 16px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        cursor: pointer;
        height: 100%;
    }
    .custom-options {
        position: absolute;
        top: calc(100% + 4px);
        left: 0;
        right: 0;
        background: white;
        border: 1px solid #ddd;
        border-radius: 8px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        z-index: 10;
        display: none;
        max-height: 110px; /* Approx 3 items (each ~36px) */
        overflow-y: auto;
    }
    .custom-select.open .custom-options {
        display: block;
    }
    .custom-option {
        padding: 8px 16px;
        cursor: pointer;
        transition: background 0.2s;
    }
    .custom-option:hover {
        background: #f7fafd;
    }
    .custom-option.selected {
        background: #001b4c;
        color: white;
    }
    .search-icon-text {
        color: #999;
        font-size: 18px;
        transition: opacity 0.2s;
    }
    .search-input:focus-within .search-icon-text {
        display: none;
    }
"""

# Replace old filter-select CSS with new custom-select CSS
content = re.sub(
    r'\.filter-select\s*\{.*?\}(?=\s*\.guru-grid)',
    css_addition.strip(),
    content,
    flags=re.DOTALL
)

# 2. Modify search input html to hide placeholder / search word
# We will just change the search icon span and input.
search_html_old = r'<span class="material-symbols-outlined" style="color: #999; font-size: 18px;">search</span>\s*<input type="text" id="search-guru" placeholder="Cari nama atau mata pelajaran...">'

search_html_new = r'''<span class="material-symbols-outlined search-icon-text">search</span>
                <input type="text" id="search-guru" placeholder="Cari nama atau mata pelajaran..." onfocus="this.placeholder=''" onblur="this.placeholder='Cari nama atau mata pelajaran...'">'''

content = re.sub(search_html_old, search_html_new, content)


# 3. Replace <select> with <div class="custom-select">
# First, read the subjects from teachers.json
with open('teachers.json', 'r') as f:
    data = json.load(f)

subjects = data['subjects']

options_html = '<div class="custom-option selected" data-value="">Semua Mata Pelajaran</div>\n'
for subject in subjects:
    options_html += f'                <div class="custom-option" data-value="{subject}">{subject}</div>\n'

custom_select_html = f'''<div class="custom-select" id="custom-filter-guru">
                <div class="custom-select-trigger">
                    <span>Semua Mata Pelajaran</span>
                    <span class="material-symbols-outlined" style="font-size: 16px;">expand_more</span>
                </div>
                <div class="custom-options">
                    {options_html}
                </div>
            </div>'''

content = re.sub(
    r'<select class="filter-select" id="filter-guru">.*?</select>',
    custom_select_html,
    content,
    flags=re.DOTALL
)

# 4. Replace JS
old_js = r'<script>\s*document\.addEventListener\(\'DOMContentLoaded\', function\(\) \{.*?</script>'

new_js = '''<script>
    document.addEventListener('DOMContentLoaded', function() {
        const searchInput = document.getElementById('search-guru');
        const customSelect = document.getElementById('custom-filter-guru');
        const selectTrigger = customSelect.querySelector('.custom-select-trigger');
        const customOptions = customSelect.querySelectorAll('.custom-option');
        const guruCards = document.querySelectorAll('.guru-card');
        
        let currentSubject = "";

        // Custom Dropdown Logic
        selectTrigger.addEventListener('click', function(e) {
            customSelect.classList.toggle('open');
            e.stopPropagation();
        });

        document.addEventListener('click', function(e) {
            if (!customSelect.contains(e.target)) {
                customSelect.classList.remove('open');
            }
        });

        customOptions.forEach(option => {
            option.addEventListener('click', function() {
                const val = this.getAttribute('data-value');
                const text = this.textContent;
                
                customOptions.forEach(opt => opt.classList.remove('selected'));
                this.classList.add('selected');
                
                selectTrigger.querySelector('span').textContent = text;
                customSelect.classList.remove('open');
                
                currentSubject = val;
                filterTeachers();
            });
        });

        function filterTeachers() {
            const searchTerm = searchInput.value.toLowerCase();

            guruCards.forEach(card => {
                const name = card.getAttribute('data-name');
                const subject = card.getAttribute('data-subject');
                
                const matchesSearch = name.includes(searchTerm) || subject.toLowerCase().includes(searchTerm);
                const matchesSubject = currentSubject === '' || subject === currentSubject;

                if (matchesSearch && matchesSubject) {
                    card.style.display = 'block';
                } else {
                    card.style.display = 'none';
                }
            });
        }

        searchInput.addEventListener('input', filterTeachers);
    });
</script>'''

content = re.sub(old_js, new_js, content, flags=re.DOTALL)

with open('pages/tentang-kami/komponen.html', 'w', encoding='utf-8') as f:
    f.write(content)

