import asyncio
import sys
import os

# Ensures Python can find the 'src' directory when running main.py directly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.scrapers.devpost import DevpostScraper

async def main():
    print(">_ Starting OpenSpark Bot Engine...")
    devpost = DevpostScraper()
    
    print(f">_ Fetching live data from {devpost.base_url}...")
    raw_html = await devpost.fetch_raw_data()
    
    print(">_ Parsing items...")
    parsed_items = devpost.parse_data(raw_html)
    
    print(f"\n>_ Successfully extracted {len(parsed_items)} items from Devpost:")
    for item in parsed_items[:3]:
        print(f" - {item['title']} | {item['url']}")

if __name__ == "__main__":
    asyncio.run(main())