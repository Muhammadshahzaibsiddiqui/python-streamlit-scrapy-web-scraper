# Web Scraper with Streamlit UI

This project is a **web scraper** built with **Scrapy, Selenium, and Streamlit**.  
It allows users to **input any valid URL**, verify its availability, scrape the rendered HTML using Selenium, and **view, download, and inspect the scraped output directly from a web UI**.

---

## 🚀 Features

- 🌐 Accept **any URL** from user input  
- ✅ Validate URL format and confirm **HTTP 200 response**  
- 🧠 Render JavaScript-heavy pages using **Selenium**  
- 🕷 Scrape pages using **Scrapy**  
- 🖥 Interactive **Streamlit UI**  
- 📄 View scraped **HTML source code**  
- 🌍 Preview scraped HTML in the browser  
- ⬇️ Download scraped files directly  
- 📁 Custom output file name support  

---
## 📦 Requirements
- **Python 3.9 or higher**
- **Google Chrome / Chromium**
- **pip** (Python package manager)
Install all required dependencies using:
---

## 🧩 Dependencies
```bash
pip install -r requirements.txt
```
---
## ▶️ How to Run
```bash
streamlit run app.py
```

## 🖼 Demo

![Scraper Demo](demo.png)

> This image shows the Streamlit UI where a user enters a URL, runs the scraper, previews the HTML, and downloads the file.