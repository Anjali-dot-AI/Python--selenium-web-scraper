from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver =  webdriver.Chrome()
query = "AC"
driver.get(f"https://www.amazon.in/s?k={query}&crid=1TFOZNC3YJZDV&sprefix=ac%2Caps%2C356&ref=nb_sb_noss_2")

elem = driver.find_element(By.CLASS_NAME, "puis-card-container")
print(elem.text)
time.sleep(6)
driver.close()