import subprocess
import sys

def run_script(script_name):
    print(f"\n{'='*50}")
    print(f"🚀 RUNNING: {script_name}")
    print(f"{'='*50}")
    
    result = subprocess.run([sys.executable, script_name])
    
    if result.returncode != 0:
        print(f"\n❌ ERROR: {script_name} failed. Stopping pipeline.")
        sys.exit(1)

if __name__ == '__main__':
    # 1. Scrape the Wiki (Takes ~10 mins)
    run_script('items_scraper.py')
    
    # 2. Re-apply your custom Void/N'tormat DB fixes
    run_script('fix_db.py')
    
    # 3. Download images and update DB to local paths, then create an html file to audit the pulled images
    run_script('download_images.py')
    run_script('audit_images.py')
    
    # 4. Export to JSON (using the new local paths) and clean formatting
    run_script('export.py')
    
    print("\n🎉 PIPELINE COMPLETE! You can now rebuild Docker.")
