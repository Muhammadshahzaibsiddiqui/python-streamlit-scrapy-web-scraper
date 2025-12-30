from shutil import which

BOT_NAME = "web_scrape"
SPIDER_MODULES = ["web_scrape.spiders"]
NEWSPIDER_MODULE = "web_scrape.spiders"
ROBOTSTXT_OBEY = True

SELENIUM_DRIVER_NAME = 'chrome'
SELENIUM_DRIVER_EXECUTABLE_PATH = which('chromedriver')
chrome_path = which("chrome") or which("chrome.exe")
SELENIUM_DRIVER_BINARY_LOCATION = "C:\Program Files\Google\Chrome\Application\chrome.exe" # change path according to your chrome installation path
SELENIUM_DRIVER_ARGUMENTS = [
    '--headless',
    '--no-sandbox',
    '--disable-dev-shm-usage',
    '--disable-gpu'
]
DOWNLOADER_MIDDLEWARES = {}
DOWNLOAD_DELAY = 3