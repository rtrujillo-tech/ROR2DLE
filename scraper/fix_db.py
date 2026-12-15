import sqlite3

DB_NAME = 'ror2.db'

def apply_manual_fixes():
    print("Applying manual database fixes...")
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # 1. Fix Unknown Stacking
    cursor.execute("UPDATE items SET stack = 'No Stacking' WHERE LOWER(stack) = 'unknown' OR stack IS NULL OR stack = '';")

    # 2. Void Rarities
    cursor.executescript('''
        UPDATE items SET tier = 'Void (Common)' WHERE name IN ('Needletick', 'Safer Spaces', 'Weeping Fungus', 'Lost Seer''s Lenses', 'Encrusted Key');
        UPDATE items SET tier = 'Void (Uncommon)' WHERE name IN ('Plasma Shrimp', 'Polylute', 'Singularity Band', 'Voidsent Flame', 'Lysate Cell', 'Tentabauble');
        UPDATE items SET tier = 'Void (Legendary)' WHERE name IN ('Benthic Bloom', 'Pluripotent Larva');
        UPDATE items SET tier = 'Void (Boss)' WHERE name = 'Newly Hatched Zoea';
        UPDATE items SET tier = 'Lunar' WHERE name = 'Egocentrism';
        UPDATE items SET tier = 'Equipment' WHERE name = 'Executive Card';
    ''')

    # 3. Manually add N'tormat (if it doesn't exist)
    cursor.execute("SELECT id FROM items WHERE name = 'N''tormat'")
    if not cursor.fetchone():
        # 🚨 FIX: Removed 'type' from the column list and 'Page' from the values
        cursor.execute('''
            INSERT INTO items (name, tier, description, category, dlc, unlock, stack, image_url)
            VALUES ('N''tormat', 'Page', 'The N''tormat is a Curio, or Key Item, exclusive to the Hallowed Concepts expansion. It has 7 Pages, each of which activates a different ability that can be used once per stage. Acquiring a Page curses the next Teleporter Event.', 'Lore', 'Hallowed Concepts', 'None', 'No Stacking', './assets/images/Ntormat.png')
        ''')
        print("  Added N'tormat manually.")

    conn.commit()
    conn.close()
    print("Manual fixes applied successfully.")

if __name__ == '__main__':
    apply_manual_fixes()
