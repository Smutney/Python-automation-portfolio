"""
Simple Web Scraper
Extract data from websites and save to CSV
"""

import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime

class WebScraper:
    """Simple web scraper for extracting data from websites"""
    
    def __init__(self, url):
        self.url = url
        self.soup = None
        self.data = []
        
    def fetch_page(self):
        """Fetch webpage content"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(self.url, headers=headers, timeout=10)
            response.raise_for_status()
            
            self.soup = BeautifulSoup(response.content, 'html.parser')
            print(f"✓ Successfully fetched: {self.url}")
            return True
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Error fetching page: {e}")
            return False
    
    def extract_links(self):
        """Extract all links from the page"""
        if not self.soup:
            print("✗ No page loaded")
            return []
        
        links = []
        for a_tag in self.soup.find_all('a', href=True):
            link = {
                'text': a_tag.get_text(strip=True),
                'url': a_tag['href']
            }
            links.append(link)
        
        print(f"✓ Found {len(links)} links")
        return links
    
    def extract_images(self):
        """Extract all images from the page"""
        if not self.soup:
            print("✗ No page loaded")
            return []
        
        images = []
        for img in self.soup.find_all('img'):
            image = {
                'src': img.get('src', ''),
                'alt': img.get('alt', '')
            }
            images.append(image)
        
        print(f"✓ Found {len(images)} images")
        return images
    
    def extract_text_by_tag(self, tag_name):
        """Extract text from specific HTML tags"""
        if not self.soup:
            print("✗ No page loaded")
            return []
        
        elements = self.soup.find_all(tag_name)
        texts = [elem.get_text(strip=True) for elem in elements]
        
        print(f"✓ Found {len(texts)} <{tag_name}> elements")
        return texts
    
    def extract_by_class(self, class_name):
        """Extract elements by CSS class"""
        if not self.soup:
            print("✗ No page loaded")
            return []
        
        elements = self.soup.find_all(class_=class_name)
        results = [elem.get_text(strip=True) for elem in elements]
        
        print(f"✓ Found {len(results)} elements with class '{class_name}'")
        return results
    
    def save_to_csv(self, data, filename):
        """Save scraped data to CSV file"""
        if not data:
            print("✗ No data to save")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"{filename}_{timestamp}.csv"
        
        try:
            keys = data[0].keys()
            with open(output_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=keys)
                writer.writeheader()
                writer.writerows(data)
            
            print(f"✓ Data saved to {output_file}")
            
        except Exception as e:
            print(f"✗ Error saving to CSV: {e}")

# Example usage
if __name__ == "__main__":
    # Example: Scrape a website
    scraper = WebScraper("https://example.com")
    
    if scraper.fetch_page():
        # Extract different types of data
        links = scraper.extract_links()
        images = scraper.extract_images()
        headings = scraper.extract_text_by_tag('h2')
        
        # Save links to CSV
        if links:
            scraper.save_to_csv(links, "scraped_links")
