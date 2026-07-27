import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# ----------------------------
# User Input
# ----------------------------
search = input("Enter search term: ").strip()
url = f"https://mdcomputers.in/index.php?route=product/search&search={search.replace(' ', '+')}"

# ----------------------------
# Chrome Setup
# ----------------------------
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

driver.get(url)

# ----------------------------
# Wait until products load
# ----------------------------
WebDriverWait(driver, 20).until(
    EC.presence_of_element_located(
        (By.CSS_SELECTOR, ".product-grid-item")
    )
)

cards = driver.find_elements(By.CSS_SELECTOR, ".product-grid-item")

print(f"Cards Found: {len(cards)}")

products = []

for card in cards:
    try:
        # Product Name
        name = card.find_element(
            By.CSS_SELECTOR,
            "h3.product-entities-title a"
        ).text.strip()

        if not name:
            continue

        name_lower = name.lower()

        # Skip non-storage accessories
        if "usb cable" in name_lower or "cable" in name_lower:
            continue

        # Keep only storage devices
        if not (
            "ssd" in name_lower
            or "hard drive" in name_lower
            or "harddisk" in name_lower
            or "portable" in name_lower
            or "passport" in name_lower
            or "elements" in name_lower
            or "expansion" in name_lower
            or "my book" in name_lower
        ):
            continue

        # Product Link
        link = card.find_element(
            By.CSS_SELECTOR,
            "h3.product-entities-title a"
        ).get_attribute("href")

        # Price
        try:
            price = card.find_element(
                By.CSS_SELECTOR,
                ".price .ins"
            ).text.strip()
        except:
            try:
                price = card.find_element(
                    By.CSS_SELECTOR,
                    ".price"
                ).text.strip()
            except:
                price = "N/A"

        # Availability
        try:
            availability = card.find_element(
                By.CSS_SELECTOR,
                ".stock"
            ).text.strip()
        except:
            availability = "Available"

        products.append({
            "Product Name": name,
            "Price": price,
            "Availability": availability,
            "Product Link": link
        })

    except Exception:
        continue

driver.quit()

# ----------------------------
# Save CSV
# ----------------------------
df = pd.DataFrame(products)

print("\nProducts Found:", len(df))
print(df)

df.to_csv("products.csv", index=False)

print("\nproducts.csv saved successfully!")