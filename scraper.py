import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://books.toscrape.com/"

# Send GET request
response = requests.get(url)

# Check if request was successful
if response.status_code == 200:
    print("Website Connected Successfully!")
else:
    print("Failed to Connect")
    exit()

# Parse HTML
soup = BeautifulSoup(response.text, "lxml")

# Find all books
books = soup.find_all("article", class_="product_pod")

# Empty list
book_data = []

# Loop through books
for book in books:

    # Book Title
    title = book.h3.a["title"]

    # Price
    price = book.find("p", class_="price_color").text

    # Availability
    availability = book.find("p", class_="instock availability").text.strip()

    # Rating
    rating = book.p["class"][1]

    # Store Data
    book_data.append({
        "Title": title,
        "Price": price,
        "Availability": availability,
        "Rating": rating
    })

# Convert into DataFrame
df = pd.DataFrame(book_data)

# Display Data
print(df)

# Save to CSV
df.to_csv("books.csv", index=False)

print("\nData Saved Successfully!")