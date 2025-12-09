import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from selenium.webdriver import Keys
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

BASE_URL = 'http://uitestingplayground.com/progressbar'

s = Service(r'./chromedriver.exe')
driver = webdriver.Chrome (service=s)
driver.maximize_window()
driver.get(BASE_URL)

start_button = driver.find_element(By.ID, 'startButton').click()
time.sleep(3)

while True:
    progressBar = driver.find_element(By.ID, 'progressBar')
    value = progressBar.get_attribute('aria-valuenow')

    if int(value) == 75:
        break
time.sleep(0.01)

stop_button = driver.find_element(By.ID, 'stopButton').click()
time.sleep(2)
driver.quit()



