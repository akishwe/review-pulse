BOT_NAME = "scraper_engine"
SPIDER_MODULES = ["scraper_engine.spiders"]
NEWSPIDER_MODULE = "scraper_engine.spiders"

# --- Standard 3.a: Ethics & Identification ---
# Identify your bot clearly to be a "good citizen" of the web.
USER_AGENT = "ReviewPulseBot/1.0 (+http://yourdomain.com)"

# --- Standard 3.a & 4.c: Performance & Politeness ---
ROBOTSTXT_OBEY = True
CONCURRENT_REQUESTS_PER_DOMAIN = 1 
DOWNLOAD_DELAY = 2  # Respectful 2-second delay between requests

# --- Standard 3.b: Data Quality & Encoding ---
# UTF-8 is vital for BERT to handle emojis and special characters correctly
FEED_EXPORT_ENCODING = "utf-8"

# --- Standard 4.a: Pipeline Integration ---
# Defines exactly where and how the raw data is stored for the ML pipeline
FEEDS = {
    'data/raw/reviews.json': {
        'format': 'json',
        'encoding': 'utf8',
        'store_empty': False,
        'fields': ['url', 'review_text', 'rating', 'date'],
        'indent': 4,
        'overwrite': True  # Fresh data for every run; avoids duplicate analysis
    },
}

# --- Technical Standards for Compatibility ---
# Ensures Scrapy uses the modern Asyncio loop, matching FastAPI
REQUEST_FINGERPRINTER_IMPLEMENTATION = "2.7"
TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"