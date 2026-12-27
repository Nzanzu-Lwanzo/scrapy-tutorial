import scrapy 
from scrapy.http.response.text import TextResponse
from os import path
from pathlib import Path

class QuoteSpider(scrapy.Spider):
    name = "quotes"

    # Replaces the start() method, call these urls and parse() automatically
    start_urls = [
        "https://citations.ouest-france.fr/citations-frantz-fanon-3320.html"
    ]


    # async def start(self):
    #     urls = [
    #         "https://citations.ouest-france.fr/citations-frantz-fanon-3320.html"
    #     ]

    #     for url in urls:
    #         yield scrapy.Request(url,callback=self.parse)

    def parse(self,response:TextResponse):
        name = self.get_name_from_url(response.url)
        filename = f"{name}.html"
        Path(filename).write_bytes(response.body)
        self.log(f"Saved response body to : {filename}")

    def get_name_from_url(self,url:str)->str:
        basename = path.basename(url)
        (filename,extension) = path.splitext(basename)
        return filename