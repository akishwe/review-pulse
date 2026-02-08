import scrapy

class ReviewItem(scrapy.Item):
    url = scrapy.Field()
    review_text = scrapy.Field()
    rating = scrapy.Field()
    date = scrapy.Field()  # This was missing!