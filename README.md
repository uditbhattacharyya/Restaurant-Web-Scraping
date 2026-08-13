# Web Scraping Project - Book Data

## Project Overview

This project is a Python-based web scraping project that extracts book information from the Books to Scrape website.

The project collects data from the first 5 pages of the website and stores the extracted information in a CSV file.

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas

## Data Collected

The following information is collected:

- Book Name
- Price
- Rating

## Project Workflow

1. Send a request to the website.
2. Parse the HTML content using BeautifulSoup.
3. Extract book name, price, and rating.
4. Collect data from multiple pages.
5. Store the data in a Pandas DataFrame.
6. Export the final dataset as a CSV file.

## Project Files

Restaurant-Web-Scraping/
├── scraper.py
├── books_data.csv
└── README.md

## How to Run

Install the required libraries:

pip install requests beautifulsoup4 pandas

Run the Python script:

python scraper.py

After running the script, the scraped data will be saved as:

books_data.csv