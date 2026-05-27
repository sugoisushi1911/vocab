import json
import math

INPUT = "gre_words_classified.json"
OUTPUT = "gre_mobile.html"

WORDS_PER_PAGE = 20

with open(INPUT) as f:
    data = json.load(f)

total_pages = math.ceil(len(data) / WORDS_PER_PAGE)

html = f"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>GRE Words</title>

<style>
body {{
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, sans-serif;
    background: #0f172a;
    color: #e2e8f0;
}}

.container {{
    padding: 16px;
}}

.card {{
    background: #1e293b;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 16px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.4);
}}

.word {{
    font-size: 20px;
    font-weight: bold;
    color: #38bdf8;
    margin-bottom: 10px;
}}

.label {{
    font-weight: bold;
    color: #94a3b8;
}}

.synonyms {{
    color: #a78bfa;
}}

.nav {{
    position: sticky;
    top: 0;
    background: #0f172a;
    padding: 10px;
    text-align: center;
    border-bottom: 1px solid #334155;
}}

button {{
    background: #38bdf8;
    border: none;
    padding: 10px 16px;
    margin: 5px;
    border-radius: 8px;
    font-weight: bold;
}}
</style>

<script>
let currentPage = 1;
const totalPages = {total_pages};

function showPage(page) {{
    if (page < 1 || page > totalPages) return;

    currentPage = page;

    document.querySelectorAll('.page').forEach(p => p.style.display = 'none');
    document.getElementById('page-' + page).style.display = 'block';

    document.getElementById('page-indicator').innerText = `Page ${{page}} / ${{totalPages}}`;
}}

function nextPage() {{
    showPage(currentPage + 1);
}}

function prevPage() {{
    showPage(currentPage - 1);
}}

window.onload = () => showPage(1);
</script>

</head>
<body>

<div class="nav">
    <button onclick="prevPage()">⬅ Prev</button>
    <span id="page-indicator"></span>
    <button onclick="nextPage()">Next ➡</button>
</div>
"""

# 🔹 Generate pages
for i in range(total_pages):
    start = i * WORDS_PER_PAGE
    end = start + WORDS_PER_PAGE
    chunk = data[start:end]

    html += f'<div class="container page" id="page-{i+1}" style="display:none;">'

    for item in chunk:
        synonyms = ", ".join(item.get("synonyms", []))

        html += f"""
        <div class="card">
            <div class="word">{item.get("word","")}</div>

            <div><span class="label">Meaning:</span><br>{item.get("meaning","")}</div><br>

            <div><span class="label">Example:</span><br>{item.get("example","")}</div><br>

            <div class="synonyms"><span class="label">Synonyms:</span><br>{synonyms}</div>
        </div>
        """

    html += "</div>"

html += "</body></html>"

with open(OUTPUT, "w") as f:
    f.write(html)

print("✅ Mobile HTML generated")
