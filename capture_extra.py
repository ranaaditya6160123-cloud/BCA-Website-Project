import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_argument('--headless=new')
chrome_options.add_argument('--window-size=1400,900')
chrome_options.add_argument('--disable-gpu')
chrome_options.add_argument('--no-sandbox')

driver = webdriver.Chrome(options=chrome_options)
try:
    driver.get('http://localhost:5174/')
    time.sleep(1)
    # Set logged in user id
    driver.execute_script("localStorage.setItem('id', '6aaa47aed893514f7c302d08');")
    
    # 1. Cart
    driver.get('http://localhost:5174/cart')
    time.sleep(2)
    driver.save_screenshot('screenshots/customer_cart.png')
    print('customer_cart saved with live user')

    # 2. Orders
    driver.get('http://localhost:5174/orders')
    time.sleep(2)
    driver.save_screenshot('screenshots/customer_orders.png')
    print('customer_orders saved')

    # 3. Product Details
    driver.get('http://localhost:5174/prodDetail/6aaa4646007a37ee10de9546')
    time.sleep(2)
    driver.save_screenshot('screenshots/customer_prod_details.png')
    print('customer_prod_details saved')
finally:
    driver.quit()
print('All customer live screenshots complete!')
