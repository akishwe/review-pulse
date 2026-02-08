from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.services.scraper_service import scraper_service
import os
import json

router = APIRouter()

@router.post("/scrape")
async def start_scraping(url: str):
    """
    Standard 3.b: Trigger the Scraper and wait for data generation.
    """
    try:
        # This calls the Crochet-wrapped runner we made in the previous step
        scraper_service.run_spider(url)
        
        return {
            "status": "success", 
            "message": f"Scraping completed for {url}",
            "output_file": "data/raw/reviews.json"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/reviews")
async def get_scraped_data():
    """
    Standard 1.a: Validate and return the scraped data.
    """
    file_path = 'data/raw/reviews.json'
    if not os.path.exists(file_path):
        return {"message": "No data found. Please run the /scrape endpoint first."}
    
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return {"count": len(data), "data": data}