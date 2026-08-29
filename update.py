import json
import re

with open('teachers.json', 'r') as f:
    data = json.load(f)

teachers = data['teachers']
subjects = data['subjects']

# Generate options
options_html = '<option value="">Semua Mata Pelajaran</option>\n'
for subject in subjects:
    options_html += f'                <option value="{subject}">{subject}</option>\n'

# Generate teacher cards
cards_html = ''
for t in teachers:
    cards_html += f'''
            <div class="guru-card" data-subject="{t['subject']}" data-name="{t['name'].lower()}">
                <img src="{t['path']}" alt="{t['name']}">
                <h4>{t['name']}</h4>
                <p>Guru {t['subject']}</p>
            </div>'''

# Generate JS
js_code = '''
<script>
    document.addEventListener('DOMContentLoaded', function() {
        const searchInput = document.getElementById('search-guru');
        const filterSelect = document.getElementById('filter-guru');
        const guruCards = document.querySelectorAll('.guru-card');

        function filterTeachers() {
            const searchTerm = searchInput.value.toLowerCase();
            const selectedSubject = filterSelect.value;

            guruCards.forEach(card => {
                const name = card.getAttribute('data-name');
                const subject = card.getAttribute('data-subject');
                
                const matchesSearch = name.includes(searchTerm) || subject.toLowerCase().includes(searchTerm);
                const matchesSubject = selectedSubject === '' || subject === selectedSubject;

                if (matchesSearch && matchesSubject) {
                    card.style.display = 'block';
                } else {
                    card.style.display = 'none';
                }
            });
        }

        searchInput.addEventListener('input', filterTeachers);
        filterSelect.addEventListener('change', filterTeachers);
    });
</script>
'''

with open('pages/tentang-kami/komponen.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the filter-select options
content = re.sub(
    r'<select class="filter-select".*?</select>',
    f'<select class="filter-select" id="filter-guru">\n{options_html}            </select>',
    content,
    flags=re.DOTALL
)

# Replace the guru-grid content
content = re.sub(
    r'<div class="guru-grid">.*?</div>\s*<button class="btn-lihat-semua">',
    f'<div class="guru-grid" id="guru-grid">{cards_html}\n        </div>\n        <button class="btn-lihat-semua">',
    content,
    flags=re.DOTALL
)

# Add id to search input
content = content.replace('<input type="text" placeholder="Cari nama atau mata pelajaran...">', '<input type="text" id="search-guru" placeholder="Cari nama atau mata pelajaran...">')

# Append JS before </body>
content = content.replace('</body>', f'{js_code}\n</body>')

with open('pages/tentang-kami/komponen.html', 'w', encoding='utf-8') as f:
    f.write(content)

