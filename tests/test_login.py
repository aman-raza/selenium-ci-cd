from pages.login_page import LoginPage


def test_login_success(driver):
    p = LoginPage(driver)
    p.open('https://example.com/login')
    p.login('testuser', 'password')
    assert 'Dashboard' in driver.title or 'dashboard' in driver.page_source.lower()