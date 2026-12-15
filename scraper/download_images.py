import sqlite3
import requests
import os
import re

DB_NAME = 'ror2.db'
USER_AGENT = 'RoR2dle-Project/1.0'
# Where the images will be saved (inside your website folder)
IMG_DIR = '../assets/images'

def download_images():
    # Create the images directory if it doesn't exist
    os.makedirs(IMG_DIR, exist_ok=True)
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, name, image_url FROM items WHERE image_url IS NOT NULL AND image_url != ''")
    items = cursor.fetchall()
    
    print(f"Downloading images for {len(items)} items...")
    
    for item_id, name, url in items:
        # Clean the URL (remove the ?hash at the end)
        clean_url = url.split('?')[0]
        
        # Create a safe file name (e.g., "N'tormat" -> "Ntormat.png")
        safe_name = re.sub(r'[^a-zA-Z0-9_-]', '', name.replace(' ', '_'))
        filename = f"{safe_name}.png"
        filepath = os.path.join(IMG_DIR, filename)
        
        # The new local path that goes into the database/HTML
        local_url = f"./assets/images/{filename}"
        
        try:
            print(f"  Fetching: {name}...")
            response = requests.get(clean_url, headers={'User-Agent': USER_AGENT}, timeout=10)
            
            if response.status_code == 200:
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                # Update DB to local path
                cursor.execute("UPDATE items SET image_url = ? WHERE id = ?", (local_url, item_id))
            else:
                print(f"    [!] 404 Not Found: {name}. You will need to add this manually.")
                # Point it to the local path anyway so you know where to put the manual image
                cursor.execute("UPDATE items SET image_url = ? WHERE id = ?", (local_url, item_id))
                
        except Exception as e:
            print(f"    [!] Error downloading {name}: {e}")
            
    conn.commit()
    conn.close()
    print("\nDone! Images downloaded and database updated.")

if __name__ == '__main__':
    download_images()
