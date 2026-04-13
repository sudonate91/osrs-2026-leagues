# OSRS 2026 Leagues Tools

Tools for maintaining OSRS Demonic Pacts League data.

## 📂 Project Structure

```
osrs-2026-leagues/
├── wiki_scraper/           # Wiki scraping tools
│   ├── scraper.py         # Main scraper module
│   ├── scrape_leagues.py  # Script to scrape all league pages
│   ├── update_wiki.bat    # Windows quick-run
│   ├── README.md
│   └── output/            # Scraped data (gitignored)
│       ├── latest/        # Most recent scrape
│       └── TIMESTAMP/     # Archived scrapes
├── quick_start.bat
└── requirements.txt       # Python dependencies
```

## 🚀 Quick Start

**Super Easy Mode:**  
Double-click `quick_start.bat` in the root directory

**Or manually:**

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Scrape Wiki Pages

```bash
cd wiki_scraper
python scrape_leagues.py
```

**Or:** Double-click `wiki_scraper/update_wiki.bat`

### 3. Find Your Data

Check `wiki_scraper/output/`:
- **`osrs_league_latest_YYYYMMDD.zip`** - Latest zip with date (easy to upload!)
- **`latest/pages.json`** - All pages in one JSON (BEST for ChatGPT)
- **`latest/pages/*.txt`** - Individual text files per page
- **`latest/combined.txt`** - All pages combined
- **`latest/index.json`** - Summary index
- **`osrs_league_TIMESTAMP.zip`** - Full timestamped archive

## 📁 Output Format (Optimized for ChatGPT)

### pages.json
```json
[
  {
    "title": "Demonic Pacts League",
    "url": "https://oldschool.runescape.wiki/w/Demonic_Pacts_League",
    "content": "clean page text with headings and tables...",
    "links": ["/w/Subpage1", "/w/Subpage2"],
    "headings": [{"level": 2, "text": "Overview"}],
    "tables": [{"rows": [["Header1", "Header2"]]}],
    "scraped_at": "2026-04-13T11:30:00"
  }
]
```

### Individual .txt files
```
Title: Demonic Pacts League
URL: https://oldschool.runescape.wiki/w/Demonic_Pacts_League

[clean content - nav/footer/ads stripped]
```

## 🔄 Updating Content

Wiki gets updated frequently during the league! Re-run to pull latest:

```bash
cd wiki_scraper
python scrape_leagues.py
```

Creates timestamped archive + updates `wiki_scraper/output/latest/`

## 💡 Tips

1. **For ChatGPT**: Upload `wiki_scraper/output/osrs_league_latest_YYYYMMDD.zip` - easiest option!
2. **Or JSON**: Upload `wiki_scraper/output/latest/pages.json` - structured and complete
3. **Individual files**: Use `wiki_scraper/output/latest/pages/*.txt` if you prefer separate files
4. **Track changes**: Compare timestamped folders to see wiki updates
5. **Automation**: Schedule daily runs to keep data fresh

## 🛠️ Programmatic Usage

```python
from wiki_scraper.scraper import OSRSWikiScraper

scraper = OSRSWikiScraper()

# Scrape all pages
pages = scraper.scrape_all_pages("Demonic_Pacts_League")

# Save in ChatGPT-optimized format
scraper.save_for_chatgpt(pages, "wiki_scraper/output/my_export")

# Create zip
scraper.create_zip("wiki_scraper/output/my_export", "my_export")

# Access data
for page in pages:
    print(f"{page['title']}: {len(page['links'])} links")
    print(f"  Headings: {[h['text'] for h in page['headings']]}")
    print(f"  Tables: {len(page['tables'])}")
```

## 📝 License

Personal/Educational use for OSRS Leagues 2026

---

**League Info:**
- Start: April 15, 2026
- End: June 10, 2026 (8 weeks)
- Wiki: https://oldschool.runescape.wiki/w/Demonic_Pacts_League