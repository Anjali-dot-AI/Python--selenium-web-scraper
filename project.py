from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
driver =  webdriver.Chrome()
query = "Mobile"
file =0
for i in range(1,7):
    driver.get(f"https://www.flipkart.com/search?q={query}&page{i}mobile&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off")
    elems = driver.find_elements(By.CLASS_NAME, "jIjQ8S")

    print(f"{len(elems)} items found")
    for elem in elems:
        d= elem.get_attribute("outerHTML")
        with open(f"data/{query}_{file}.html","w", encoding ="utf-8") as f:
            f.write(d)
            file +=1

 

    time.sleep (6)
    driver.close()