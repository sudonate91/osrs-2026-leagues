@echo off
echo ========================================
echo  OSRS Wiki Scraper - Quick Start
echo ========================================
echo.
echo This will scrape all Demonic Pacts League wiki pages
echo.
pause

cd wiki_scraper
python scrape_leagues.py

echo.
echo ========================================
echo Check wiki_scraper/output/ for your files!
echo ========================================
echo.
cd ..
pause
