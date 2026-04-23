import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

CHROME_DRIVER_PATH = "C:\\Users\\kiabo\\Downloads\\Compressed\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe"
SIMILAR_ACCOUNT = "bnar_h_bayz"
EMAIL = "green_modern_planet"
PASSWORD = "Jpmym3"


class InstaFollower:
    def __init__(self, path):
        s = Service(path)
        self.driver = webdriver.Chrome(service=s)

    def login(self):                                          # ← 4 spaces indent
        self.driver.get("https://www.instagram.com/accounts/login/")
        time.sleep(2)

        email = self.driver.find_element(By.NAME, "email")
        email.send_keys(EMAIL)

        password = self.driver.find_element(By.NAME, "pass")
        password.send_keys(PASSWORD)

        time.sleep(2)
        password.send_keys(Keys.ENTER)

        try:
            time.sleep(10)
            wait = WebDriverWait(self.driver, 10)
            not_now_btn = wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//div[@role='button' and text()='Not now']")
            ))
            not_now_btn.click()
        except:
            print("No 'Not Now' popup appeared, continuing...")


        try:
            time.sleep(10)
            close_popup = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//button[text()='Not Now']"))
            )
            close_popup.click()
        except:
            print("No notifications popup appeared, continuing...")

    def find_followers(self):
        time.sleep(3)
        self.driver.get(f"https://www.instagram.com/{SIMILAR_ACCOUNT}/")
        time.sleep(3)

        followers = self.driver.find_element(By.PARTIAL_LINK_TEXT, 'followers')
        followers.click()

        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']"))
        )
        time.sleep(2)

        for i in range(10):  # increase this number to load more followers
            try:
                # Scroll the last visible follower item into view instead
                follower_items = self.driver.find_elements(
                    By.XPATH, "//div[@role='dialog']//div[contains(@class,'x1qnrgzn')]"
                )
                if follower_items:
                    self.driver.execute_script(
                        "arguments[0].scrollIntoView();", follower_items[-1]
                    )
                    print(f"Scrolled to item {len(follower_items)} — scroll {i + 1}")
                time.sleep(2)
            except Exception as e:
                print(f"Scroll failed: {e}")

    def follow(self):
        # Wait for the dialog to be present
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']"))
        )

        # Target the Follow divs directly by their text content
        all_follow_buttons = self.driver.find_elements(
            By.XPATH, "//div[@role='dialog']//div[text()='Follow']"
        )
        print(f"Found {len(all_follow_buttons)} Follow buttons")

        for button in all_follow_buttons:
            try:
                self.driver.execute_script("arguments[0].click();", button)  # JS click bypasses overlay issues
                print("Followed someone")
                time.sleep(10)
            except ElementClickInterceptedException:
                try:
                    cancel_button = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, "//button[text()='Cancel']"))
                    )
                    cancel_button.click()
                except:
                    pass
            except Exception as e:
                print(f"Could not click button: {e}")

# ← No indent (outside the class)
bot = InstaFollower(CHROME_DRIVER_PATH)
bot.login()
bot.find_followers()
bot.follow()