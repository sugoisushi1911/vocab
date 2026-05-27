import json
import math
from collections import defaultdict

INPUT = "gre_words_classified.json"
WORDS_PER_PAGE = 20

with open(INPUT, "r", encoding="utf-8") as f:
    data = json.load(f)

# Group words by tier
tiers = defaultdict(list)

for item in data:
    tier_value = item.get("tier", 4)
    tier = f"tier_{tier_value}"
    tiers[tier].append(item)

# Ensure files are generated in correct order
ordered_tiers = ["tier_1", "tier_2", "tier_3", "tier_4"]

for tier_name in ordered_tiers:
    words = tiers.get(tier_name, [])

    if not words:
        print(f"⚠ No words found for {tier_name}")
        continue

    total_pages = math.ceil(len(words) / WORDS_PER_PAGE)
    output_file = f"vocab_{tier_name}.html"

    html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{tier_name.replace('_', ' ').title()} Vocabulary</title>

<style>
body {{
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, sans-serif;
    background: #f8fafc;
    color: #1e293b;
}}

.container {{
    padding: 16px;
}}

.card {{
    background: #ffffff;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 16px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    border: 1px solid #e2e8f0;
}}

.word {{
    font-size: 22px;
    font-weight: bold;
    color: #0284c7;
    margin-bottom: 10px;
}}

.label {{
    font-weight: bold;
    color: #475569;
}}

.synonyms {{
    color: #7c3aed;
}}

.nav {{
    position: sticky;
    top: 0;
    background: #ffffff;
    padding: 12px;
    text-align: center;
    border-bottom: 1px solid #cbd5e1;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    z-index: 100;
}}

button {{
    background: #0ea5e9;
    color: white;
    border: none;
    padding: 10px 16px;
    margin: 5px;
    border-radius: 8px;
    font-weight: bold;
    cursor: pointer;
    font-size: 14px;
}}

button:hover {{
    background: #0284c7;
}}

.title {{
    text-align: center;
    font-size: 24px;
    font-weight: bold;
    padding: 16px;
    color: #0f172a;
}}

.page-indicator {{
    font-weight: bold;
    color: #334155;
    margin: 0 10px;
}}
</style>

<script>
let currentPage = 1;
const totalPages = {total_pages};

function showPage(page) {{
    if (page < 1 || page > totalPages) return;

    currentPage = page;

    document.querySelectorAll('.page').forEach(p => p.style.display = 'none');

    const current = document.getElementById('page-' + page);
    if (current) {{
        current.style.display = 'block';
    }}

    document.getElementById('page-indicator').innerText =
        `Page ${{page}} / ${{totalPages}}`;
}}

function nextPage() {{
    if (currentPage < totalPages) {{
        showPage(currentPage + 1);
        window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}
}}

function prevPage() {{
    if (currentPage > 1) {{
        showPage(currentPage - 1);
        window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}
}}

window.onload = () => {{
    showPage(1);
}};
</script>
</head>
<body>

<div class="title">
    {tier_name.replace('_', ' ').title()} Vocabulary
</div>

<div class="nav">
    <button onclick="prevPage()">⬅ Prev</button>
    <span class="page-indicator" id="page-indicator"></span>
    <button onclick="nextPage()">Next ➡</button>
</div>
"""

    for i in range(total_pages):
        start = i * WORDS_PER_PAGE
        end = start + WORDS_PER_PAGE
        chunk = words[start:end]

        html += f'<div class="container page" id="page-{i+1}" style="display:none;">'

        for item in chunk:
            word = item.get("word", "")
            meaning = item.get("meaning", "")
            example = item.get("example", "")
            synonyms = ", ".join(item.get("synonyms", []))

            html += f"""
            <div class="card">
                <div class="word">{word}</div>

                <div>
                    <span class="label">Meaning:</span><br>
                    {meaning}
                </div>
                <br>

                <div>
                    <span class="label">Example:</span><br>
                    {example}
                </div>
                <br>

                <div class="synonyms">
                    <span class="label">Synonyms:</span><br>
                    {synonyms}
                </div>
            </div>
            """

        html += "</div>"

    html += """
</body>
</html>
"""

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"✅ Generated {output_file}")

print("🎉 All vocabulary HTML files generated successfully.")
