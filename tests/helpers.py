from datetime import date, timedelta
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

EMAIL = "admin@bellastudio.test"
PASSWORD = "BellaStudio123"

def login(driver):
    driver.find_element(By.ID, "loginEmail").send_keys(EMAIL)
    driver.find_element(By.ID, "loginPassword").send_keys(PASSWORD)
    driver.find_element(By.ID, "loginForm").submit()
    driver.wait.until(EC.visibility_of_element_located((By.ID, "appView")))

def nav(driver, view):
    driver.find_element(By.CSS_SELECTOR, f'[data-view="{view}"]').click()
    driver.wait.until(EC.visibility_of_element_located((By.ID, f"{view}View")))

def open_new(driver, entity):
    driver.find_element(By.CSS_SELECTOR, f'[data-testid="{entity}-create"]').click()
    driver.wait.until(
        lambda d: d.find_element(By.ID, "entityDialog").get_attribute("open") is not None
    )

def save(driver):
    driver.find_element(By.CSS_SELECTOR, '#entityForm button[type="submit"]').click()

def field(driver, name):
    return driver.find_element(By.NAME, name)

def set_input(driver, name, value):
    elem = driver.find_element(By.NAME, name)
    driver.execute_script("arguments[0].value = arguments[1];", elem, value)

def select_option(driver, name, visible_text):
    Select(driver.find_element(By.NAME, name)).select_by_visible_text(visible_text)

def create_client(driver, name="Ana Pérez", phone="8095551234", email="ana@example.com"):
    nav(driver, "clients")
    open_new(driver, "client")
    field(driver, "name").send_keys(name)
    field(driver, "phone").send_keys(phone)
    field(driver, "email").send_keys(email)
    save(driver)
    driver.wait.until(lambda d: name in d.find_element(By.ID, "clientsTable").text)

def create_service(driver, name="Peinado", duration="45", price="950"):
    nav(driver, "services")
    open_new(driver, "service")
    field(driver, "name").send_keys(name)
    field(driver, "description").send_keys("Servicio de prueba")
    field(driver, "duration").clear()
    field(driver, "duration").send_keys(duration)
    field(driver, "price").clear()
    field(driver, "price").send_keys(price)
    save(driver)
    driver.wait.until(lambda d: name in d.find_element(By.ID, "servicesTable").text)

def future_date(days=7):
    return (date.today() + timedelta(days=days)).isoformat()

def create_appointment(driver, day=None, time="10:30"):
    nav(driver, "appointments")
    open_new(driver, "appointment")
    select_option(driver, "clientId", "Ana Pérez")
    select_option(driver, "serviceId", "Manicure")
    set_input(driver, "date", day or future_date())
    set_input(driver, "time", time)
    save(driver)
    driver.wait.until(
        lambda d: "Ana Pérez" in d.find_element(By.ID, "appointmentsTable").text
    )

def rows_text(driver, table_id):
    return driver.find_element(By.ID, table_id).text

def find_action_button(driver, table_id, attribute, value):
    return driver.find_element(
        By.CSS_SELECTOR, f'#{table_id} button[{attribute}="{value}"]'
    )

def first_button(driver, table_id, attribute):
    return driver.find_element(By.CSS_SELECTOR, f'#{table_id} button[{attribute}]')

def accept_alert(driver):
    alert = driver.switch_to.alert
    text = alert.text
    alert.accept()
    return text