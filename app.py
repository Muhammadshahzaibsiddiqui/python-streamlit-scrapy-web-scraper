import streamlit as st
import subprocess
import os
import requests

st.set_page_config(page_title="Web Scraper", layout="wide")

st.title("📈 Web Scraper")
st.markdown("Scrape web data using Scrapy + Selenium")

url = st.text_input("Enter the URL to scrape", "")

run_btn = st.button("🚀 Run Scraper")

status_box = st.empty()

def check_url(url):
    """Check if URL is reachable and returns HTTP 200"""
    try:
        response = requests.head(url, allow_redirects=True, timeout=5)
        print(f"URL check response code: {response.status_code}")
        return response.status_code == 200
    except requests.RequestException as e:
        print(f"URL check error: {e}")
        return False

def run_scraper():
    
    if not check_url(url):
        st.error("❌ URL is not reachable. Please check the URL and try again.")
        return
    
    st.info("Starting scraper...")

    process = subprocess.Popen(
        ["scrapy", "crawl", "web_scrapy", "-a", f"url={url}"],
        cwd=os.getcwd(),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    stdout, stderr = process.communicate()
    
    # if stdout:
    #     st.text("STDOUT:")
    #     st.code(stdout)

    # if stderr:
    #     st.text("STDERR:")
    #     st.code(stderr)

    if process.returncode == 0:
        st.success("Scraper finished successfully")
    else:
        st.error("Scraper failed ❌")

    output_file = os.path.join("output", "scraped_data", 'scraped_data.html')
    if os.path.exists(output_file):
        # st.success(f"Scraping completed ✅\nSaved: {output_file}")

        # Read HTML content
        with open(output_file, "r", encoding="utf-8") as f:
            html_content = f.read()

        # Show HTML code in a box
        # st.subheader("📝 HTML Code Preview")
        # st.code(html_content, language="html")

        # Download button
        st.download_button(
            label="⬇️ Download HTML File",
            data=html_content,
            file_name="scraped_data_output.html",
            mime="text/html"
        )
        
        # Render HTML visually in browser
        st.subheader("🌐 HTML Render Preview")
        st.components.v1.html(html_content, height=600, scrolling=True)
        
    else:
        st.warning("Scraping finished but file not found ⚠️")
        
if run_btn:
    if not url.strip():
        st.error("Please enter a valid URL to scrape.") 
    else:
        run_scraper()