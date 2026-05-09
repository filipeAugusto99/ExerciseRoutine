import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By


load_dotenv()

# ----------------  Step 1 - Setup, Chrome Profile and Basic Navigation ----------------

# CONST
ACC_EMAIL = os.environ["EMAIL"]
ACC_PASSWORD = os.environ["PASSWORD"]
GYM_URL = "https://appbrewery.github.io/gym/"


chrome_option = webdriver.ChromeOptions()
# Keep the browser open if the script finishes or crashes.
# If True, you need to *manually* QUIT Chrome before you re-run the script.
chrome_option.add_experimental_option("detach", True)
# Create a folder for the Chrome Profile Selenium will use every time
user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
# include double -- for command line argument to Chrome
chrome_option.add_argument(f"--user-data-dir={user_data_dir}")
driver = webdriver.Chrome(options=chrome_option)


# Scrapping URL of the gym web
driver.get(GYM_URL)