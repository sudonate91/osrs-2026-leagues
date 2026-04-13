#!/usr/bin/env python3
"""
OSRS Wiki Scraper - Optimized for ChatGPT consumption
Uses MediaWiki Export API for clean wikitext extraction
"""

import re
import json
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
import html2text


class OSRSWikiScraper:
    """Scraper for OSRS Wiki pages using MediaWiki Export API"""
    
    def __init__(self, base_url: str = "https://oldschool.runescape.wiki"):
        self.base_url = base_url
        self.export_url = f"{base_url}/w/Special:Export"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'OSRS-Wiki-Scraper/1.0 (Educational/Personal Use)'
        })
    
    def get_all_subpages(self, page_name: str) -> List[str]:
        """
        Get all subpages for a given page using PrefixIndex
        
        Args:
            page_name: Base page name (e.g., 'Demonic_Pacts_League')
            
        Returns:
            List of page names (not paths)
        """
        # Start with the main page
        pages = [page_name]
        
        # Get subpages from PrefixIndex
        prefix_url = f"{self.base_url}/w/Special:PrefixIndex/{page_name}%2F"
        
        try:
            response = self.session.get(prefix_url)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'lxml')
            
            # Find all page links in the prefix index
            content = soup.find('div', {'class': 'mw-prefixindex-body'})
            if content:
                for link in content.find_all('a'):
                    href = link.get('href', '')
                    if href.startswith('/w/') and page_name in href:
                        page = href.replace('/w/', '')
                        if page not in pages:
                            pages.append(page)
        except Exception as e:
            print(f"Warning: Could not fetch subpages: {e}")
        
        return pages
    
    def scrape_page(self, page_name: str) -> Dict:
        """
        Scrape a wiki page and return ChatGPT-optimized data
        
        Args:
            page_name: Page name (e.g., 'Demonic_Pacts_League')
            
        Returns:
            Dictionary with title, url, content, links, headings, tables
        """
        url = f"{self.base_url}/w/{page_name}"
        
        # Get rendered HTML
        response = self.session.get(url)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'lxml')
        
        # Extract title
        title_elem = soup.find('h1', {'id': 'firstHeading'})
        title = title_elem.get_text(strip=True) if title_elem else page_name
        
        # Extract main content
        content_div = soup.find('div', {'id': 'mw-content-text'})
        if not content_div:
            content_div = soup.find('div', {'class': 'mw-parser-output'})
        
        if not content_div:
            return {
                'title': title,
                'url': url,
                'content': '',
                'links': [],
                'headings': [],
                'tables': []
            }
        
        # Extract internal wiki links
        links = []
        for link in content_div.find_all('a', href=True):
            href = link['href']
            if href.startswith('/w/') and ':' not in href:  # Skip special pages
                links.append(href)
        links = list(dict.fromkeys(links))  # Remove duplicates, preserve order
        
        # Extract headings (structure)
        headings = []
        for header in content_div.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
            level = int(header.name[1])
            text = header.get_text(strip=True)
            # Skip edit buttons
            for edit_span in header.find_all('span', {'class': 'mw-editsection'}):
                edit_span.decompose()
            text = header.get_text(strip=True)
            if text:
                headings.append({
                    'level': level,
                    'text': text
                })
        
        # Extract tables (preserve structure as text)
        tables = []
        for idx, table in enumerate(content_div.find_all('table', {'class': ['wikitable', 'infobox']})):
            table_data = {
                'index': idx,
                'rows': []
            }
            
            for row in table.find_all('tr'):
                cells = []
                for cell in row.find_all(['th', 'td']):
                    cells.append(cell.get_text(strip=True))
                if cells:
                    table_data['rows'].append(cells)
            
            if table_data['rows']:
                tables.append(table_data)
        
        # Convert to clean text using html2text
        h = html2text.HTML2Text()
        h.ignore_links = False
        h.ignore_images = True  # Skip images for cleaner text
        h.ignore_emphasis = False
        h.body_width = 0  # Don't wrap lines
        h.skip_internal_links = False
        
        # Remove navigation, footer, etc.
        for unwanted in content_div.find_all(['div'], {'class': ['navbox', 'noprint', 'mw-editsection']}):
            unwanted.decompose()
        
        clean_content = h.handle(str(content_div))
        
        return {
            'title': title,
            'url': url,
            'content': clean_content.strip(),
            'links': links,
            'headings': headings,
            'tables': tables,
            'scraped_at': datetime.now().isoformat()
        }
    
    def scrape_all_pages(self, base_page: str) -> List[Dict]:
        """
        Scrape a base page and all its subpages
        
        Args:
            base_page: Base page name (e.g., 'Demonic_Pacts_League')
            
        Returns:
            List of page data dictionaries
        """
        print(f"Discovering all pages for: {base_page}")
        page_names = self.get_all_subpages(base_page)
        
        print(f"\nFound {len(page_names)} pages to scrape:")
        for i, name in enumerate(page_names, 1):
            print(f"  {i}. {name}")
        print()
        
        all_pages = []
        for idx, page_name in enumerate(page_names, 1):
            try:
                print(f"[{idx}/{len(page_names)}] Scraping: {page_name}")
                data = self.scrape_page(page_name)
                all_pages.append(data)
            except Exception as e:
                print(f"  ✗ Error: {e}")
        
        return all_pages
    
    def save_for_chatgpt(self, pages: List[Dict], output_dir: Path):
        """
        Save pages in ChatGPT-optimized formats
        
        Saves:
        1. pages.json - Single JSON file with all pages
        2. pages/*.txt - Individual text files per page
        3. combined.txt - All pages in one text file
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # 1. Save as single JSON (ChatGPT's preferred format)
        json_file = output_dir / "pages.json"
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(pages, f, indent=2, ensure_ascii=False)
        print(f"\n✓ Saved JSON: {json_file}")
        
        # 2. Save individual text files
        pages_dir = output_dir / "pages"
        pages_dir.mkdir(exist_ok=True)
        
        for page in pages:
            # Create safe filename
            safe_name = re.sub(r'[^\w\s-]', '', page['title']).strip().replace(' ', '_')
            safe_name = re.sub(r'[-\s]+', '_', safe_name)
            
            txt_file = pages_dir / f"{safe_name}.txt"
            
            content = f"""Title: {page['title']}
URL: {page['url']}

{page['content']}
"""
            
            with open(txt_file, 'w', encoding='utf-8') as f:
                f.write(content)
        
        print(f"✓ Saved {len(pages)} text files to: {pages_dir}")
        
        # 3. Save combined file
        combined_file = output_dir / "combined.txt"
        with open(combined_file, 'w', encoding='utf-8') as f:
            for page in pages:
                f.write(f"# PAGE: {page['title']}\n")
                f.write(f"URL: {page['url']}\n\n")
                f.write(page['content'])
                f.write("\n\n" + "="*80 + "\n\n")
        
        print(f"✓ Saved combined file: {combined_file}")
        
        # 4. Save summary index
        index_file = output_dir / "index.json"
        index_data = {
            'total_pages': len(pages),
            'scraped_at': datetime.now().isoformat(),
            'pages': [
                {
                    'title': p['title'],
                    'url': p['url'],
                    'headings_count': len(p.get('headings', [])),
                    'links_count': len(p.get('links', [])),
                    'tables_count': len(p.get('tables', []))
                }
                for p in pages
            ]
        }
        
        with open(index_file, 'w', encoding='utf-8') as f:
            json.dump(index_data, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Saved index: {index_file}")
        
        return {
            'json': json_file,
            'pages_dir': pages_dir,
            'combined': combined_file,
            'index': index_file
        }
    
    def create_zip(self, output_dir: Path, zip_name: str = None) -> Path:
        """
        Create a zip file of the scraped data
        
        Args:
            output_dir: Directory containing the scraped data
            zip_name: Optional custom zip filename (without .zip extension)
            
        Returns:
            Path to created zip file
        """
        output_dir = Path(output_dir)
        
        if not output_dir.exists():
            raise ValueError(f"Output directory does not exist: {output_dir}")
        
        # Determine zip filename
        if zip_name:
            zip_file = output_dir.parent / f"{zip_name}.zip"
        else:
            # Use directory name
            zip_file = output_dir.parent / f"{output_dir.name}.zip"
        
        print(f"\nCreating zip archive...")
        
        # Create zip file
        with zipfile.ZipFile(zip_file, 'w', zipfile.ZIP_DEFLATED) as zipf:
            # Add all files from output directory
            for file_path in output_dir.rglob('*'):
                if file_path.is_file():
                    # Store with relative path
                    arcname = file_path.relative_to(output_dir.parent)
                    zipf.write(file_path, arcname)
        
        # Get zip size
        zip_size_mb = zip_file.stat().st_size / (1024 * 1024)
        
        print(f"✓ Created zip: {zip_file}")
        print(f"  Size: {zip_size_mb:.2f} MB")
        
        return zip_file
