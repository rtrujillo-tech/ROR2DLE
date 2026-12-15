import sqlite3
import json
import os
import re

DB_NAME = 'ror2.db'
OUTPUT_PATH = '../data/content/items.json' 

def clean_description(desc):
    if not desc: return desc
    desc = re.sub(r'\{\{\s*[Cc]olor\s*\|[^|]+\|([^}]+)\}\}', r'\1', desc)
    desc = re.sub(r'\{\{\s*[Ss]tack\s*\|([^}]+)\}\}', r'\1', desc)
    desc = re.sub(r'\{\{[^{}|]+\|([^}]+)\}\}', r'\1', desc)
    desc = re.sub(r'[Cc]olor\|[a-zA-Z]\|', '', desc)
    desc = desc.replace('{{', '').replace('}}', '')
    desc = desc.replace('\\r\\n', ' ').replace('\\n', ' ').replace('\\r', ' ')
    desc = desc.replace('\r', ' ').replace('\n', ' ')
    desc = re.sub(r'\s+', ' ', desc)
    return desc.strip()

def export_db_to_json():
    print("Connecting to database...")
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # 🚨 Removed 'type', added 'color'
    cursor.execute('SELECT name, tier, description, category, dlc, unlock, stack, image_url, color FROM items')
    
    item_json = []
    for r in cursor.fetchall():
        item_json.append({
            "name": r[0], 
            "tier": r[1], 
            "description": clean_description(r[2]), 
            "category": r[3], 
            "dlc": r[4], 
            "unlock": clean_description(r[5]), 
            "stack": r[6], 
            "image_url": r[7],
            "color": r[8] # 🚨 New color field
        })
        
    conn.close()

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f: 
        json.dump(item_json, f, indent=4)
        
    print(f"Success! Exported {len(item_json)} items to {OUTPUT_PATH}")

if __name__ == '__main__':
    export_db_to_json()
