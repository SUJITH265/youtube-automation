from selenium.webdriver.common.keys import Keys
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class YouTubePage:

    def __init__(self, driver):
        self.driver = driver

    # Locators
    search_box = (By.XPATH, "//*[@name='search_query']")
    video_titles = (By.XPATH, "//a[@id='video-title']")
    subscriptions_btn = (By.XPATH, "//a[@title='Subscriptions']")
    sign_in_btn = (By.XPATH, "//a[contains(@href,'accounts.google.com')]")
    you_otpion = (By.XPATH,"//a[@aria-label='You']")
    Enjoy_text = (By.XPATH, "//div[contains(text(),'Enjoy your favourite videos')]")
    Music_button = (By.XPATH, "//span[normalize-space()='Music']")

    def open_youtube(self):
        self.driver.get("https://www.youtube.com")
        time.sleep(10)

    def click_subscriptions(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.subscriptions_btn)
        ).click()

    def click_you(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.you_otpion)
        ).click()

    def is_sign_in_present(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.sign_in_btn)
            )
            return True
        except:
            return False

    def is_enjoy_text_present(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.Enjoy_text)
            )
            return True
        except:
            return False
    
    def open_youtube(self):
        self.driver.get("https://www.youtube.com")


    def search_movie(self, movie_name):
        self.driver.find_element(*self.search_box).click()
        search = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.search_box)
        )
        search.clear()
        search.send_keys(movie_name + Keys.ENTER)

    def get_video_titles(self):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(self.video_titles)
        )
        elements = self.driver.find_elements(*self.video_titles)
        return [el.text.lower() for el in elements if el.text]

    def Music_button_present(self):
        WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(self.Music_button)
        )
        return Music_button.is_displayed()

