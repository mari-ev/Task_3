from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException, StaleElementReferenceException, NoSuchElementException

from data import TIMEOUT
import time

class BasePage:
    def __init__(self, driver, url):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(driver, TIMEOUT)

    def open(self):
        self.driver.get(self.url)


    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
    
    def send_keys(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def is_element_visible(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def get_current_url(self):
        return self.driver.current_url

    def wait_for_url_contains(self, url_part):
        self.wait.until(EC.url_contains(url_part))

    def wait_for_modal_overlay_to_disappear(self, modal_locator, timeout=None):
        wait = WebDriverWait(self.driver, timeout) if timeout is not None else self.wait
        wait.until(EC.invisibility_of_element_located(modal_locator))

    def safe_click(self, locator, modal_locator=None, max_retries=5, hover_before_click=False):
        wait = self.wait
        actions = ActionChains(self.driver)

        for _ in range(max_retries):
            try:
                if modal_locator is not None:
                    wait.until(EC.invisibility_of_element_located(modal_locator))
            
                element = wait.until(EC.element_to_be_clickable(locator))
            
                if hover_before_click:
                    actions.move_to_element(element).perform()
                    wait.until(lambda d: element.is_displayed())
            
                element.click()
                return

            except (ElementClickInterceptedException, StaleElementReferenceException, NoSuchElementException):
                continue

        raise TimeoutException()
    
    def wait_for_element_text_not_equal(self, locator, forbidden_text, timeout=None):
        if timeout is None:
           timeout = self.wait._timeout

        return self.wait.until(
            lambda d: (
                (elem := EC.visibility_of_element_located(locator)(d)).text.strip()
            ) != forbidden_text and (elem.text.strip() or False),
        )

    def drag_and_drop_via_js(self, source_locator, target_locator):
        """
        Эмуляция Drag-and-Drop через JS.
        """
        source = self.wait.until(EC.element_to_be_clickable(source_locator))
        target = self.wait.until(EC.presence_of_element_located(target_locator))

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
            source
        )

        import time
        time.sleep(0.3)

        script = (
            "var source = arguments[0];"
            "var target = arguments[1];"
            "var dt = new DataTransfer();"
            "dt.setData('text/plain', 'ingredient_moved');"
            "dt.files = [];"
            ""
            "var dragStartEvent = new DragEvent('dragstart', {bubbles: true, cancelable: true, dataTransfer: dt});"
            "source.dispatchEvent(dragStartEvent);"
            ""
            "var dragOverEvent = new DragEvent('dragover', {bubbles: true, cancelable: true, dataTransfer: dt});"
            "dragOverEvent.preventDefault();"
            "target.dispatchEvent(dragOverEvent);"
            ""
            "var dropEvent = new DragEvent('drop', {bubbles: true, cancelable: true, dataTransfer: dt});"
            "dropEvent.preventDefault();"
            "target.dispatchEvent(dropEvent);"
            ""
            "var dragEndEvent = new DragEvent('dragend', {bubbles: true, cancelable: true, dataTransfer: dt});"
            "source.dispatchEvent(dragEndEvent);"
        )

        self.driver.execute_script(script, source, target)
        return True