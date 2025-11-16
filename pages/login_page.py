class LoginPage:
    def __init__(self, driver):
        self.driver = driver
    def open(self, url):
        self.driver.get(url)
    def login(self, username, password):
        self.driver.find_element('name', 'username').send_keys(username)
        self.driver.find_element('name', 'password').send_keys(password)
        self.driver.find_element('css selector', 'button[type=submit]').click()