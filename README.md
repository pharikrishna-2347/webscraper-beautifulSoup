# Company Details Web Scraping

## Description

This Python script scrapes company information from AmbitionBox.com **for demo purposes**. It collects details such as company names, ratings (out of 5), company types, locations, and aspects that companies are highly rated for and critically rated for. The script iterates through the first 10 pages of the company listings and compiles the data into a pandas DataFrame.

## Requirements

- Python 3.x
- Libraries:
  - pandas
  - numpy
  - requests
  - beautifulsoup4
  - lxml (for BeautifulSoup parser)

## Installation

1. Ensure Python 3.x is installed on your system.
2. Install the required libraries using pip:

   ```
   pip install pandas numpy requests beautifulsoup4 lxml
   ```

## Usage

1. Navigate to the directory containing `main.py`.
2. Run the script:

   ```
   python main.py
   ```

The script will scrape data from https://www.ambitionbox.com/list-of-companies?page=1 to page=10, process the HTML content, and create a DataFrame with the extracted information.

## Output

The script generates a pandas DataFrame named `final` containing the following columns:
- Name: Company name
- Rating(out of 5): Company rating
- Type: Company type
- Locations: Company locations
- Highly Rated For: Positive aspects
- Critically Rated For: Negative aspects

**Note:** The current script does not save the DataFrame to a file. To persist the data, you can add the following line at the end of the script:

```python
final.to_csv('companies.csv', index=False)
```

This will save the data to a CSV file named `companies.csv`.

## Important Notes

- **Web Scraping Ethics:** Ensure compliance with AmbitionBox's terms of service and robots.txt. Web scraping may be subject to legal restrictions.
- **Headers:** The script uses a User-Agent header to mimic a browser request. This helps avoid being blocked, but be respectful and do not overload the server.
- **Error Handling:** The script includes basic error handling (e.g., for missing locations), but you may encounter issues if the website structure changes.
- **Rate Limiting:** Consider adding delays between requests to avoid being rate-limited by the website.

