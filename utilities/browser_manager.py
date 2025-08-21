from selenium import webdriver

class BrowserManager:
    def __init__(self):
        self.driver = None

    def start_browser(self, browser="chrome"):
        if browser.lower() == "chrome":
            self.driver = webdriver.Chrome()
        elif browser.lower() == "firefox":
            self.driver = webdriver.Firefox()
        else:
            raise Exception(f"Browser {browser} not supported")
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
        return self.driver

    def quit_browser(self):
        if self.driver:
            self.driver.quit()
