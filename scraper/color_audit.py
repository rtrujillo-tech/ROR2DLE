import sqlite3
import os

DB_NAME = 'ror2.db'
OUTPUT_HTML = 'color_audit.html'

def generate_audit():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT name, tier, color, image_url FROM items WHERE color IS NOT NULL")
    items = cursor.fetchall()
    conn.close()

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>ROR2 Color Audit</title>
        <style>
            body { background: #1a1a1a; color: white; font-family: sans-serif; padding: 20px; }
            .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(160px, 1fr)); gap: 10px; }
            .card { background: #2a2a2a; border: 1px solid #444; padding: 10px; text-align: center; border-radius: 8px; }
            .card img { width: 48px; height: 48px; object-fit: contain; }
            .name { font-size: 12px; font-weight: bold; margin-top: 5px; }
            .color { font-size: 14px; font-weight: bold; color: #05d9e8; }
        </style>
    </head>
    <body>
        <h1>Color Audit</h1>
        <div class="grid">
    """

    for name, tier, color, url in items:
        display_url = f"../{url[2:]}" if url.startswith('./') else url
        html += f"""
            <div class="card">
                <img src="{display_url}" onerror="this.style.display='none'">
                <div class="name">{name}</div>
                <div class="color">{color}</div>
            </div>
        """

    html += "</div></body></html>"

    with open(OUTPUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Open {OUTPUT_HTML} to audit colors.")

if __name__ == '__main__':
    generate_audit()
