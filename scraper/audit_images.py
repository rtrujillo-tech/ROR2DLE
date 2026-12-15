import sqlite3
import os

DB_NAME = 'ror2.db'
OUTPUT_HTML = 'image_audit.html'

def generate_audit():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Only get items that have images
    cursor.execute("SELECT name, tier, image_url FROM items WHERE image_url IS NOT NULL AND image_url != ''")
    items = cursor.fetchall()
    conn.close()

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>ROR2 Image Audit</title>
        <style>
            body { background: #1a1a1a; color: white; font-family: sans-serif; padding: 20px; }
            .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 15px; }
            .card { background: #2a2a2a; border: 1px solid #444; padding: 10px; text-align: center; border-radius: 8px; }
            .card img { width: 64px; height: 64px; object-fit: contain; margin-bottom: 10px; }
            .name { font-size: 12px; font-weight: bold; margin-bottom: 4px; }
            .tier { font-size: 10px; color: #888; text-transform: uppercase; }
            .missing { color: #ff4444; font-size: 12px; margin-bottom: 10px; }
        </style>
    </head>
    <body>
        <h1>Image Audit</h1>
        <div class="grid">
    """

    for name, tier, url in items:
        # If it's a local path, we need to make it relative to the scraper folder for the browser to see it
        display_url = url
        if url.startswith('./'):
            display_url = f"../{url[2:]}" 

        img_tag = f'<img src="{display_url}" onerror="this.style.display=\'none\'; this.parentElement.innerHTML += \'<div class=\\\'missing\\\'>MISSING</div>\';">'
        
        html += f"""
            <div class="card">
                {img_tag}
                <div class="name">{name}</div>
                <div class="tier">{tier}</div>
            </div>
        """

    html += """
        </div>
    </body>
    </html>
    """

    with open(OUTPUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html)
        
    print(f"Success! Open {OUTPUT_HTML} in your browser to audit the images.")

if __name__ == '__main__':
    generate_audit()
