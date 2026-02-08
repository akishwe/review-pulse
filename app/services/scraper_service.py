import subprocess
import os
import sys
from loguru import logger

class ScraperService:
    def run_spider(self, url: str):
        """
        Standard 4.a: Run Scrapy as a subprocess for process isolation.
        Standard 3.b: Captures logs and errors independently.
        """
        os.makedirs('data/raw', exist_ok=True)
        
        # This command is the same as typing 'scrapy crawl review_spider' in cmd
        command = [
            sys.executable, "-m", "scrapy", "crawl", "review_spider",
            "-a", f"target_url={url}"
        ]
        
        logger.info(f"Starting scraper subprocess for URL: {url}")
        
        try:
            # shell=False is a security best practice to prevent injection (Standard 5.b)
            result = subprocess.run(
                command, 
                capture_output=True, 
                text=True, 
                check=True
            )
            logger.success("Scraping subprocess completed successfully.")
            return {"status": "success", "msg": "Data harvested"}
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Scraper failed: {e.stderr}")
            return {"status": "error", "detail": e.stderr}

scraper_service = ScraperService()