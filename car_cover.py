from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
url = "https://www.olx.in/items/q-car-cover"
driver.get(url)
time.sleep(5) 

results = []
listings = driver.find_elements(By.CSS_SELECTOR, ".EIR5N") 

for item in listings:
    title = item.text
    link = item.get_attribute('href')
    results.append(f"{title} | {link}")

driver.quit()

with open("car_cover_results.txt", "w", encoding="utf-8") as file:
    for line in results:
        file.write(line + "\n")
