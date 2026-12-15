import sqlite3
import os
import subprocess
import colorsys
from colorthief import ColorThief

DB_NAME = 'ror2.db'

def get_color_name(r, g, b):
    h, s, v = colorsys.rgb_to_hsv(r/255.0, g/255.0, b/255.0)
    h *= 360
    if v < 0.15: return "Black"
    if s < 0.15:
        if v > 0.85: return "White"
        return "Grey"
    if h < 15 or h >= 345: return "Red"
    if h < 45: return "Orange"
    if h < 70: return "Yellow"
    if h < 160: return "Green"
    if h < 200: return "Cyan"
    if h < 250: return "Blue"
    if h < 290: return "Purple"
    if h < 345: return "Pink"
    return "Unknown"

def manual_pick():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Get all items and their current colors
    cursor.execute("SELECT id, name, image_url, color FROM items")
    items = cursor.fetchall()
    
    print(f"Starting manual color review for {len(items)} items...")
    print("Type a color (Red, Blue, Green, etc.) to override, or press Enter to keep the auto-guessed color.")
    print("Type 'skip' to skip this item, or 'quit' to stop and save.\n")
    
    for item_id, name, url, current_color in items:
        # Resolve the local image path
        img_path = None
        if url and url.startswith('./assets'):
            img_path = f"../{url[2:]}" 
        elif url:
            # If it's a web URL, we skip it (should be local by now)
            continue
            
        if not img_path or not os.path.exists(img_path):
            print(f"⚠️ Image not found for {name}")
            continue
            
        # 1. Open the image using the system default viewer (Linux)
        try:
            subprocess.Popen(['xdg-open', img_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception as e:
            print(f"Could not open image viewer: {e}")
            
        # 2. Get a fresh auto-guess from ColorThief (ignoring the rarity border as best we can)
        try:
            # We still crop slightly just to avoid the very outer glow
            from PIL import Image
            img = Image.open(img_path).convert("RGBA")
            w, h = img.size
            cropped = img.crop((int(w*0.15), int(h*0.15), int(w*0.85), int(h*0.85)))
            cropped.save('temp_crop.png')
            
            ct = ColorThief('temp_crop.png')
            dominant = ct.get_color(quality=10)
            auto_color = get_color_name(*dominant)
        except Exception:
            auto_color = "Unknown"

        # 3. Prompt the user
        print(f"\n--- {name} ---")
        print(f"Current DB value: {current_color}")
        print(f"Auto-detected:    {auto_color}")
        
        user_input = input("Enter correct color (or press Enter to accept auto, 'skip', or 'quit'): ").strip().capitalize()
        
        if user_input.lower() == 'quit':
            break
        elif user_input.lower() == 'skip':
            continue
        elif user_input == '':
            # Accept auto
            final_color = auto_color
        else:
            # User override
            final_color = user_input
            
        # Update DB
        cursor.execute("UPDATE items SET color = ? WHERE id = ?", (final_color, item_id))
        print(f"✅ Set to: {final_color}")
        
    conn.commit()
    conn.close()
    
    if os.path.exists('temp_crop.png'):
        os.remove('temp_crop.png')
        
    print("\nFinished! Run `python export.py` to update the JSON.")

if __name__ == '__main__':
    manual_pick()
