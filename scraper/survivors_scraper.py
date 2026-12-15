import sqlite3
import requests
import re
import json
import time
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

DB_NAME = 'ror2.db'
API_URL = 'https://riskofrain2.wiki.gg/api.php'
USER_AGENT = 'RoR2dle-Project/1.0 (Contact: your_email@example.com)'

HEALTH_PATTERN = r'\|\s*health\s*=\s*([\d,]+)'
DAMAGE_PATTERN = r'\|\s*damage\s*=\s*([\d,]+)'

def fetch_wikitext(page_title):
    session = requests.Session()
    retries = Retry(total=5, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
    session.mount('https://', HTTPAdapter(max_retries=retries))
    params = {'action': 'query', 'prop': 'revisions', 'rvprop': 'content', 'format': 'json', 'titles': page_title, 'redirects': '1'}
    response = session.get(API_URL, params=params, headers={'User-Agent': USER_AGENT})
    response.raise_for_status()
    data = response.json()
    if 'query' not in data or 'pages' not in data['query']: return ""
    pages = data['query']['pages']
    page_id = next(iter(pages))
    if 'revisions' not in pages[page_id]: return ""
    return pages[page_id]['revisions'][0]['*']

def fetch_category_members(category):
    params = {'action': 'query', 'list': 'categorymembers', 'cmtitle': category, 'cmlimit': 'max', 'format': 'json'}
    members = []
    while True:
        response = requests.get(API_URL, params=params, headers={'User-Agent': USER_AGENT})
        data = response.json()
        members.extend(data['query']['categorymembers'])
        if 'continue' in data: params.update(data['continue'])
        else: break
    return members

def is_valid_page(page_title):
    if not page_title.isascii(): return False
    if page_title.startswith('Template:') or page_title.startswith('Category:'): return False
    if page_title in ['Survivors', 'Items', 'Equipment']: return False
    if '/' in page_title or '(unreleased)' in page_title: return False
    return True

def parse_character_infobox(wikitext):
    hp_match = re.search(HEALTH_PATTERN, wikitext, re.IGNORECASE)
    damage_match = re.search(DAMAGE_PATTERN, wikitext, re.IGNORECASE)
    hp = int(hp_match.group(1).replace(',', '')) if hp_match else 0
    damage = int(damage_match.group(1).replace(',', '')) if damage_match else 0
    return {'base_hp': hp, 'base_damage': damage}

def main():
    print("Dropping and recreating survivors table...")
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('DROP TABLE IF EXISTS survivors')
    cursor.execute('''
        CREATE TABLE survivors (
            id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
            base_hp INTEGER NOT NULL, base_damage INTEGER NOT NULL
        )
    ''')
    conn.commit()

    print("Fetching Survivors...")
    survivors = []
    for member in fetch_category_members('Category:Survivors'):
        title = member['title']
        if not is_valid_page(title): continue
        print(f"  Fetching Survivor: {title}")
        wikitext = fetch_wikitext(title)
        infobox = parse_character_infobox(wikitext)
        survivors.append({'name': title, 'base_hp': infobox['base_hp'], 'base_damage': infobox['base_damage']})
        time.sleep(0.5)
        
    cursor.executemany('INSERT INTO survivors (name, base_hp, base_damage) VALUES (?, ?, ?)', 
                       [(s['name'], s['base_hp'], s['base_damage']) for s in survivors])
    conn.commit()

    print("\nExporting to JSON...")
    cursor.execute('SELECT name, base_hp, base_damage FROM survivors')
    char_json = [{"name": r[0], "base_hp": r[1], "base_damage": r[2]} for r in cursor.fetchall()]
    conn.close()

    with open('../ror2dle/assets/characters.json', 'w', encoding='utf-8') as f: 
        json.dump(char_json, f, indent=4)
        
    print(f"Success! Exported {len(char_json)} Survivors.")

if __name__ == '__main__':
    main()
