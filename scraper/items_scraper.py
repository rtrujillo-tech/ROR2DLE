import sqlite3
import requests
import re
import time
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

DB_NAME = 'ror2.db'
API_URL = 'https://riskofrain2.wiki.gg/api.php'
USER_AGENT = 'RoR2dle-Project/1.0 (Contact: your_email@example.com)'

session = requests.Session()
retries = Retry(total=5, backoff_factor=2, status_forcelist=[429, 500, 502, 503, 504])
session.mount('https://', HTTPAdapter(max_retries=retries))
session.headers.update({'User-Agent': USER_AGENT})

def fetch_wikitext(page_title):
    params = {'action': 'query', 'prop': 'revisions', 'rvprop': 'content', 'format': 'json', 'titles': page_title, 'redirects': '1'}
    try:
        response = session.get(API_URL, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        if 'query' not in data or 'pages' not in data['query']: return ""
        pages = data['query']['pages']
        page_id = next(iter(pages))
        if 'revisions' not in pages[page_id]: return ""
        return pages[page_id]['revisions'][0]['*']
    except Exception:
        return ""

def fetch_page_metadata(page_title):
    wikitext = fetch_wikitext(page_title)
    image_url = ""
    unlock_text = "None"
    
    if not wikitext: 
        return image_url, unlock_text
        
    params = {'action': 'query', 'prop': 'images', 'titles': page_title, 'format': 'json', 'imlimit': 'max'}
    try:
        response = session.get(API_URL, params=params, timeout=15)
        data = response.json()
        if 'query' in data and 'pages' in data['query']:
            pages = data['query']['pages']
            page_id = next(iter(pages))
            if 'images' in pages[page_id]:
                image_titles = [img['title'] for img in pages[page_id]['images']]
                
                best_image = None
                expected_name = page_title.lower().replace(' ', '_')
                
                for img in image_titles:
                    clean_img = img.lower().replace(' ', '_')
                    if clean_img == f"file:{expected_name}.png":
                        best_image = img
                        break
                
                if not best_image:
                    for img in image_titles:
                        clean_img = img.lower().replace(' ', '_')
                        if expected_name in clean_img and clean_img.endswith('.png'):
                            if 'concept' not in clean_img and 'art' not in clean_img and 'icon' not in clean_img:
                                best_image = img
                                break
                                
                if not best_image:
                    for img in image_titles:
                        clean_img = img.lower().replace(' ', '_')
                        if expected_name in clean_img and clean_img.endswith('.png'):
                            best_image = img
                            break
                
                if best_image:
                    p2 = {'action': 'query', 'prop': 'imageinfo', 'titles': best_image, 'iiprop': 'url', 'format': 'json'}
                    r2 = session.get(API_URL, params=p2, timeout=15).json()
                    if 'query' in r2 and 'pages' in r2['query']:
                        pg2 = r2['query']['pages']
                        pid2 = next(iter(pg2))
                        if 'imageinfo' in pg2[pid2]:
                            image_url = pg2[pid2]['imageinfo'][0]['url']
    except Exception:
        pass

    unlock_match = re.search(r'\|\s*unlock\s*=\s*([^\n|}]+)', wikitext, re.IGNORECASE)
    if unlock_match:
        unlock_raw = unlock_match.group(1).strip()
        if unlock_raw and unlock_raw.lower() not in ['none', 'n/a', '/', '-', '']:
            unlock_text = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]+)\]\]', r'\1', unlock_raw)

    return image_url, unlock_text

def fetch_category_members(category):
    params = {'action': 'query', 'list': 'categorymembers', 'cmtitle': category, 'cmlimit': 'max', 'format': 'json'}
    members = []
    while True:
        try:
            response = session.get(API_URL, params=params, timeout=15)
            data = response.json()
            members.extend(data['query']['categorymembers'])
            if 'continue' in data: params.update(data['continue'])
            else: break
        except Exception:
            break
    return members

def is_valid_page(page_title):
    if page_title.startswith('Template:') or page_title.startswith('Category:'): return False
    if page_title in ['Survivors', 'Items', 'Equipment']: return False
    if '/' in page_title or '(unreleased)' in page_title: return False
    return True

def parse_lua_module(module_name):
    print(f"Fetching central database ({module_name})...")
    lua_text = fetch_wikitext(module_name)
    if not lua_text: return {}

    item_data = {}
    matches = list(re.finditer(r'\["([^"]+)"\]\s*=\s*\{', lua_text))
    
    for i, match in enumerate(matches):
        name = match.group(1)
        start_pos = match.end()
        end_pos = matches[i + 1].start() if i + 1 < len(matches) else len(lua_text)
        table_content = lua_text[start_pos:end_pos]
        
        def get_field(field):
            m = re.search(rf"{field}\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|\[\[([^\]]*)\]\])", table_content, re.IGNORECASE)
            if m:
                return next((g for g in m.groups() if g is not None), None)
            return None

        category = "None"
        cat_match = re.search(r"Category\s*=\s*\{([^}]*)\}", table_content, re.IGNORECASE)
        if cat_match:
            tags_raw = cat_match.group(1)
            tags_list = re.findall(r'["\']([^"\']+)["\']', tags_raw)
            filtered_tags = [t for t in tags_list if t not in ['ExtractorUnitBlacklist', 'AIBlacklist', 'BrotherBlacklist']]
            if filtered_tags:
                category = ", ".join(filtered_tags)

        item_data[name] = {
            'tier': get_field('Rarity') or ('Equipment' if 'Equipment' in module_name else 'Unknown'),
            'description': get_field('Description') or get_field('Desc') or 'No description available.',
            'category': category,
            'dlc': get_field('Expansion') or 'Base Game',
            'unlock': get_field('Unlock') or 'None',
            'stack': get_field('Stack') or 'Unknown'
        }
    return item_data

def main():
    print("Dropping and recreating items table...")
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('DROP TABLE IF EXISTS items')
    
    # 🚨 Removed 'type', added 'color'
    cursor.execute('''
        CREATE TABLE items (
            id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
            tier TEXT NOT NULL, description TEXT NOT NULL,
            category TEXT, dlc TEXT, unlock TEXT, stack TEXT, image_url TEXT, color TEXT
        )
    ''')
    conn.commit()

    stats_db = {}
    stats_db.update(parse_lua_module('Module:Items/Data'))
    stats_db.update(parse_lua_module('Module:Equipment/Data'))
    
    print(f"Loaded a combined total of {len(stats_db)} items/equipment from the databases.")

    items = []
    categories = ['Category:Items', 'Category:Equipment', 'Category:Elite Equipment']
    seen_items = set()
    
    for category in categories:
        print(f"\n--- Scanning {category} ---")
        
        for member in fetch_category_members(category):
            title = member['title']
            if not is_valid_page(title) or title in seen_items: continue
                
            if title in stats_db:
                stats = stats_db[title]
                
                tier_lower = stats['tier'].lower()
                if tier_lower in ['untiered', 'unknown', 'none', ''] or 'unused' in tier_lower:
                    continue
                    
                print(f"  Fetching Metadata: {title} - {stats['tier']}")
                
                image_url, page_unlock = fetch_page_metadata(title)
                
                final_unlock = stats['unlock']
                if final_unlock == "None" and page_unlock != "None":
                    final_unlock = page_unlock
                
                items.append({
                    'name': title, 'tier': stats['tier'],
                    'description': stats['description'], 'category': stats['category'],
                    'dlc': stats['dlc'], 'unlock': final_unlock, 'stack': stats['stack'],
                    'image_url': image_url
                })
                seen_items.add(title)
                time.sleep(1.5) 

    print(f"\nSaving {len(items)} items to DB...")
    # 🚨 Updated INSERT statement
    cursor.executemany('''INSERT INTO items (name, tier, description, category, dlc, unlock, stack, image_url) 
                          VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                       [(i['name'], i['tier'], i['description'], i['category'], i['dlc'], i['unlock'], i['stack'], i['image_url']) for i in items])
    conn.commit()
    conn.close()
    print(f"Success! Scraped {len(items)} items into the database.")

if __name__ == '__main__':
    main()
