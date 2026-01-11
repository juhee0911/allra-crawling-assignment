import scrapy

class BooksSpider(scrapy.Spider):
    name = 'books'
    start_urls = ['http://books.toscrape.com/']
    
    custom_settings = {
        'FEEDS': {
            'books_data.json': {
                'format': 'json',
                'overwrite': True,
                'encoding': 'utf-8',
            },
        },
        'LOG_LEVEL': 'INFO',
    }
    
    def parse(self, response):
        """메인 페이지와 다음 페이지들을 파싱"""
        for book in response.css('article.product_pod'):
            book_url = book.css('h3 a::attr(href)').get()
            if book_url:
                yield response.follow(book_url, callback=self.parse_book_details)
        
        # 다음 페이지로 이동
        next_page = response.css('li.next a::attr(href)').get()
        if next_page:
            yield response.follow(next_page, self.parse)
    
    def parse_book_details(self, response):
        """책 상세 페이지에서 정보 추출"""
        availability_text = response.css('p.instock.availability::text').getall()
        stock_status = ''.join(availability_text).strip()
        
        yield {
            '제목': response.css('h1::text').get(),
            '가격': response.css('p.price_color::text').get(),
            '별점': response.css('p.star-rating::attr(class)').get().replace('star-rating ', ''),
            '재고상태': stock_status,
            '이미지': response.urljoin(response.css('img::attr(src)').get()),
            '카테고리': response.css('ul.breadcrumb li:nth-child(3) a::text').get(),
        }
