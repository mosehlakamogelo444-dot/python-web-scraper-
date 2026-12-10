from bs4 import BeautifulSoup
import csv

# 1. This is a FAKE website for testing. 
# On your laptop in Jan, you will replace this with: response = requests.get("https://realwebsite.com")
html_content = """
<html>
<body>
    <div class="product">
        <h2 class="name">Laptop Pro</h2>
        <span class="price">R12,500</span>
    </div>
    <div class="product">
        <h2 class="name">Wireless Mouse</h2>
        <span class="price">R350</span>
    </div>
    <div class="product">
        <h2 class="name">Mechanical Keyboard</h2>
        <span class="price">R950</span>
    </div>
</body>
</html>
"""

# 2. Parse the HTML
soup = BeautifulSoup(html_content, 'html.parser')

# 3. Find all the products
products = soup.find_all('div', class_='product')

# 4. Create a list to hold our clean data
data_to_save = []

print("--- Scraping Data ---")

for product in products:
    # Get the name
    name = product.find('h2', class_='name').text
    # Get the price
    price = product.find('span', class_='price').text
    
    print(f"Found: {name} - {price}")
    
    # Add to our list
    data_to_save.append([name, price])

# 5. Save the data to a CSV file (Excel)
with open('scraped_prices.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Product Name', 'Price']) # Header
    writer.writerows(data_to_save)

print("\n--- Data saved to scraped_prices.csv ---")
