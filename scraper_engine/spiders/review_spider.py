import scrapy
from scraper_engine.items import ReviewItem

class ReviewSpider(scrapy.Spider):
    name = "review_spider"

    def __init__(self, target_url=None, *args, **kwargs):
        super(ReviewSpider, self).__init__(*args, **kwargs)
        self.start_urls = [target_url] if target_url else []

    def parse(self, response):
        # Target the product containers
        for book in response.css('article.product_pod'):
            item = ReviewItem()
            item['url'] = response.url
            # The book title acts as our 'review' text for this test
            item['review_text'] = book.css('h3 a::attr(title)').get()
            
            # The rating is inside a class like 'star-rating Three'
            raw_rating = book.css('p.star-rating::attr(class)').get()
            item['rating'] = raw_rating.replace('star-rating ', '') if raw_rating else "N/A"
            
            item['date'] = "2026-02-08"
            
            yield item