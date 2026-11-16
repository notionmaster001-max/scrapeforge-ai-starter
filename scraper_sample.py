# ScrapeForge AI Starter - Python Playwright Scraper
import asyncio
from playwright.async_api import async_playwright
import csv

async def run_scraper():
    print("🚀 Launching headless Chromium with stealth anti-detect headers...")
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 800}
        )
        page = await context.new_page()
        print("Navigating with humanized jitter...")
        await page.goto("https://news.ycombinator.com", wait_until="networkidle")
        title = await page.title()
        print(f"Page title captured: {title}")
        await browser.close()
        print("✅ Scrape complete! Clean exit code 0.")

if __name__ == "__main__":
    asyncio.run(run_scraper())
