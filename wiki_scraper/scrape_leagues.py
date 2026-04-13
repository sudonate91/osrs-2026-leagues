#!/usr/bin/env python3
"""
Scrape all Demonic Pacts League wiki pages
Optimized output for ChatGPT consumption
"""

from pathlib import Path
from datetime import datetime
from scraper import OSRSWikiScraper


def main():
    print("=" * 70)
    print("OSRS Demonic Pacts League Wiki Scraper")
    print("Optimized for ChatGPT")
    print("=" * 70)
    print()
    
    # Initialize scraper
    scraper = OSRSWikiScraper()
    
    # Scrape all Demonic Pacts League pages
    pages = scraper.scrape_all_pages("Demonic_Pacts_League")
    
    if not pages:
        print("\n❌ No pages scraped!")
        return
    
    # Create output directories
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_base = Path("../output")
    
    # Save timestamped version
    timestamped_dir = output_base / timestamp
    files = scraper.save_for_chatgpt(pages, timestamped_dir)
    
    # Save to "latest"
    latest_dir = output_base / "latest"
    scraper.save_for_chatgpt(pages, latest_dir)
    
    # Create zip archives
    date_str = datetime.now().strftime("%Y%m%d")
    latest_zip = scraper.create_zip(latest_dir, f"osrs_league_latest_{date_str}")
    timestamped_zip = scraper.create_zip(timestamped_dir, f"osrs_league_{timestamp}")
    
    # Summary
    print("\n" + "=" * 70)
    print("✓ Scraping Complete!")
    print("=" * 70)
    print(f"\nTotal pages scraped: {len(pages)}")
    print(f"\n📁 Output locations:")
    print(f"  Timestamped: {timestamped_dir.absolute()}")
    print(f"  Latest:      {latest_dir.absolute()}")
    
    print(f"\n📄 Files created:")
    print(f"  ✓ pages.json         - All pages in one JSON (BEST for ChatGPT)")
    print(f"  ✓ pages/*.txt        - Individual text files per page")
    print(f"  ✓ combined.txt       - All pages in one text file")
    print(f"  ✓ index.json         - Summary index")
    
    print(f"\n📦 Zip archives:")
    print(f"  ✓ {latest_zip.name}")
    print(f"  ✓ {timestamped_zip.name}")
    
    print(f"\n💡 For ChatGPT:")
    print(f"  Upload zip: {latest_zip.absolute()}")
    print(f"  Or upload: {(latest_dir / 'pages.json').absolute()}")
    print(f"  Or upload individual .txt files from: {(latest_dir / 'pages').absolute()}")
    print()


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
