# OSRS Wiki Scraper

Scrapes OSRS wiki pages and outputs in ChatGPT-optimized formats.

## Quick Start

```bash
# From the wiki_scraper directory
cd wiki_scraper
python scrape_leagues.py
```

Or double-click: `update_wiki.bat`

## Output

Saved to `output/` (in this folder):

- **`osrs_league_latest_YYYYMMDD.zip`** - Latest with date (easy upload!)
- **`latest/pages.json`** - All pages in one JSON file (BEST for ChatGPT)
- **`latest/pages/*.txt`** - Individual clean text files per page  
- **`latest/combined.txt`** - All pages in one text file
- **`latest/index.json`** - Summary with page titles and stats
- **`osrs_league_TIMESTAMP.zip`** - Full timestamped archive

## Format Details

### pages.json (Recommended for ChatGPT)
```json
[
  {
    "title": "Demonic Pacts League",
    "url": "https://oldschool.runescape.wiki/w/Demonic_Pacts_League",
    "content": "clean page text...",
    "links": ["/w/Page1", "/w/Page2"],
    "headings": [{"level": 2, "text": "Overview"}],
    "tables": [{"rows": [["cell1", "cell2"]]}]
  }
]
```

### Individual .txt files
```
Title: Demonic Pacts League
URL: https://oldschool.runescape.wiki/w/Demonic_Pacts_League

[clean page content]
```

## What's Scraped

✅ Main page: Demonic_Pacts_League  
✅ All subpages discovered automatically  
✅ Clean text (nav/footer/ads removed)  
✅ Headings preserved  
✅ Tables preserved  
✅ Internal links tracked  

## Updating

Just run again to get latest wiki changes:
```bash
python scrape_leagues.py
```

Files are timestamped + saved to "latest" folder.
