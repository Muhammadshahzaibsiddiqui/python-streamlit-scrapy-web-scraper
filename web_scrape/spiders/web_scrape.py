import scrapy
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from scrapy.utils.project import get_project_settings
import os

settings = get_project_settings()

class WebSpider(scrapy.Spider):
    name = "web_scrapy"
    
    def __init__(self, url=None, filename=None, *args, **kwargs):
        super(WebSpider, self).__init__(*args, **kwargs)
        
        if not url:
            raise ValueError("Please provide a URL to scrape")
        
        self.filename = filename if filename else "scraped_data.html"
        
        # Define the output directory
        self.output_dir = os.path.join('output', 'scraped_data')
        os.makedirs(self.output_dir, exist_ok=True)
        
        # Set start_urls
        self.start_urls = [url] if url else []
        
        # Initialize Chrome options
        self.chrome_options = Options()
        self.chrome_options.binary_location = settings.get('SELENIUM_DRIVER_BINARY_LOCATION')
        for arg in settings.get('SELENIUM_DRIVER_ARGUMENTS'):
            self.chrome_options.add_argument(arg)
        
        # Use Service for specifying the ChromeDriver path
        self.chrome_service = Service(settings.get('SELENIUM_DRIVER_EXECUTABLE_PATH'))
        self.driver = None        

    def _init_driver(self):
        self.driver = webdriver.Chrome(service=self.chrome_service, options=self.chrome_options)

    def _close_driver(self):
        if self.driver:
            self.driver.quit()
            self.driver = None

    def parse(self, response):
        self._init_driver()
        self.driver.get(response.url)

        try:
            
            # Wait for the table to be visible
            WebDriverWait(self.driver, 30).until(
                # lambda d: not d.find_elements(By.CSS_SELECTOR, "img.loading-gif")
                lambda d: d.execute_script("""return document.readyState === 'complete' && Array.from(document.images).every(img => img.complete);""")
                # lambda d: d.execute_script("return document.readyState") == "complete"
                # EC.visibility_of_element_located((By.CSS_SELECTOR, '#photo_gallery'))
                # EC.visibility_of_element_located((By.CSS_SELECTOR, '#financialTab .tabs__panel--selected .tbl__wrapper table.tbl'))
            )

            # Extract the page source
            page_source = self.driver.page_source

            # Define the file path
            file_path = os.path.join(self.output_dir, self.filename)

            # Save the page source to the file
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(page_source)

        except Exception as e:
            self.logger.error(f"An error occurred while fetching data from {response.url}: {e}")

        self._close_driver()