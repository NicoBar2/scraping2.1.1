from selenium.webdriver.remote.webelement import WebElement

from data_scrapper.enums import Category

def list_input(categories: list[WebElement], category_choice: Category):
    choice = list(map(lambda x: x.text == category_choice.value, categories)).index(True)
    categories[choice].click()
    return categories[choice].text.replace(" ", "_").replace("/", "_")
