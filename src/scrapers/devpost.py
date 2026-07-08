import asyncio
from typing import List, Dict, Any

from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

from .base_scraper import BaseScraper


class DevpostScraper(BaseScraper):

    def __init__(self):
        super().__init__(
            base_url="https://devpost.com/hackathons?status[]=ended"
        )


    async def fetch_raw_data(self) -> List[str]:
        pages = []

        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)

            page = await browser.new_page()

            await page.goto(
                self.base_url,
                wait_until="domcontentloaded"
            )

            await page.wait_for_timeout(3000)

            pages.append(await page.content())

            await browser.close()

        return pages

    def parse_data(self, raw_elements: List[str]) -> List[Dict[str, Any]]:
        projects = []

        soup = BeautifulSoup(raw_elements[0], "html.parser")

        cards = soup.select(".hackathon-tile")


        for card in cards:

            try:

                title = card.select_one("h3")
                link = card.select_one("a.tile-anchor")

                prize = card.select_one(".prize-amount")

                participants = card.select_one(".participants strong")

                host = card.select_one(".host-label")

                date = card.select_one(".submission-period")

                tags = card.select(".theme-label")


                projects.append({

                    "title": title.get_text(strip=True)
                    if title else "",

                    "url": link["href"]
                    if link else "",

                    "prize": prize.get_text(strip=True)
                    if prize else "",

                    "participants": participants.get_text(strip=True)
                    if participants else "",

                    "host": host.get_text(strip=True)
                    if host else "",

                    "date": date.get_text(strip=True)
                    if date else "",

                    "tags": [
                        tag.get_text(strip=True)
                        for tag in tags
                    ],

                    "source": "devpost"

                })


            except Exception as e:
                print(e)


        return projects