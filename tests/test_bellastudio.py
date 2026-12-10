import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from tests.helpers import (
    login, nav, open_new, save, field, set_input, select_option,
    create_client, create_service, create_appointment, future_date,
    rows_text, find_action_button, first_button, accept_alert,
)

# ============ HU-01 Registrar clientes ============
def test_hu01_registrar_cliente_camino_feliz(driver):
    login(driver); nav(driver, "clients"); open_new(driver, "client")
    field(driver, "name").send_keys("María Gómez")
    field(driver, "phone").send_keys("8095551111")
    field(driver, "email").send_keys("maria@example.com")
    save(driver)
    driver.wait.until(lambda d: "María Gómez" in rows_text(d, "clientsTable"))
    assert "maria@example.com" in rows_text(driver, "clientsTable")

def test_hu01_registrar_cliente_rechaza_correo_duplicado(driver):
    login(driver); create_client(driver)
    open_new(driver, "client")
    field(driver, "name").send_keys("Otra Persona")
    field(driver, "phone").send_keys("8095552222")
    field(driver, "email").send_keys("ana@example.com")
    save(driver)
    assert "Ya existe un cliente" in driver.find_element(By.ID, "formError").text
    assert rows_text(driver, "clientsTable").count("ana@example.com") == 1

def test_hu01_registrar_cliente_limite_minimo_nombre(driver):
    login(driver); nav(driver, "clients"); open_new(driver, "client")
    field(driver, "name").send_keys("Sol")
    field(driver, "phone").send_keys("8095553333")
    field(driver, "email").send_keys("sol@example.com")
    save(driver)
    driver.wait.until(lambda d: "Sol" in rows_text(d, "clientsTable"))

# ============ HU-02 Consultar y buscar clientes ============
def test_hu02_buscar_cliente_por_nombre(driver):
    login(driver); create_client(driver, "Laura Méndez", "8095554444", "laura@example.com")
    driver.find_element(By.ID, "clientSearch").send_keys("Laura")
    assert "Laura Méndez" in rows_text(driver, "clientsTable")

def test_hu02_busqueda_cliente_sin_coincidencias(driver):
    login(driver); create_client(driver)
    driver.find_element(By.ID, "clientSearch").send_keys("NoExiste")
    assert "Aún no hay clientes registrados" in rows_text(driver, "clientsTable")

def test_hu02_busqueda_cliente_parcial_sin_distinguir_mayusculas(driver):
    login(driver); create_client(driver, "Carolina Díaz", "8095555555", "carolina@example.com")
    driver.find_element(By.ID, "clientSearch").send_keys("CAROL")
    assert "Carolina Díaz" in rows_text(driver, "clientsTable")

# ============ HU-03 Actualizar y eliminar clientes ============
def test_hu03_actualizar_datos_cliente(driver):
    login(driver); create_client(driver)
    find_action_button(driver, "clientsTable", "data-edit", "client").click()
    field(driver, "name").clear(); field(driver, "name").send_keys("Ana Actualizada")
    save(driver)
    driver.wait.until(lambda d: "Ana Actualizada" in rows_text(d, "clientsTable"))
    assert "Ana Pérez" not in rows_text(driver, "clientsTable")

def test_hu03_impedir_eliminar_cliente_con_cita_activa(driver):
    login(driver); create_client(driver); create_appointment(driver)
    nav(driver, "clients")  # la vista quedó en citas tras create_appointment
    find_action_button(driver, "clientsTable", "data-delete", "client").click()
    alert_text = accept_alert(driver)
    assert "No puedes eliminar un cliente" in alert_text
    assert "Ana Pérez" in rows_text(driver, "clientsTable")

def test_hu03_eliminar_cliente_sin_citas(driver):
    login(driver); create_client(driver)
    driver.execute_script("window.confirm = () => true")
    find_action_button(driver, "clientsTable", "data-delete", "client").click()
    driver.wait.until(
        lambda d: "Aún no hay clientes registrados" in rows_text(d, "clientsTable")
    )
    assert "Ana Pérez" not in rows_text(driver, "clientsTable")

# ============ HU-04 Registrar servicios ============
def test_hu04_registrar_servicio_camino_feliz(driver):
    login(driver); nav(driver, "services"); open_new(driver, "service")
    field(driver, "name").send_keys("Pedicure")
    field(driver, "description").send_keys("Cuidado de pies")
    field(driver, "duration").clear(); field(driver, "duration").send_keys("50")
    field(driver, "price").clear();    field(driver, "price").send_keys("1100")
    save(driver)
    driver.wait.until(lambda d: "Pedicure" in rows_text(d, "servicesTable"))
    assert "1100" in rows_text(driver, "servicesTable")

def test_hu04_rechazar_duracion_fuera_de_rango(driver):
    login(driver); nav(driver, "services"); open_new(driver, "service")
    field(driver, "name").send_keys("Servicio inválido")
    field(driver, "duration").clear(); field(driver, "duration").send_keys("10")
    field(driver, "price").clear();    field(driver, "price").send_keys("500")
    es_valido = driver.execute_script(
        "return arguments[0].checkValidity();", field(driver, "duration")
    )
    assert es_valido is False
    assert field(driver, "duration").get_attribute("min") == "15"
    save(driver)
    # La validación nativa bloquea el submit: el diálogo sigue abierto
    assert driver.find_element(By.ID, "entityDialog").get_attribute("open") is not None
    # Y el servicio inválido no entró a la tabla
    assert "Servicio inválido" not in rows_text(driver, "servicesTable")

def test_hu04_registrar_servicio_limites_superiores(driver):
    login(driver); nav(driver, "services"); open_new(driver, "service")
    field(driver, "name").send_keys("Tratamiento máximo")
    field(driver, "duration").clear(); field(driver, "duration").send_keys("300")
    field(driver, "price").clear();    field(driver, "price").send_keys("10000")
    save(driver)
    driver.wait.until(lambda d: "Tratamiento máximo" in rows_text(d, "servicesTable"))
    assert "10000" in rows_text(driver, "servicesTable")

# ============ HU-05 Consultar servicios ============
def test_hu05_consultar_servicio_existente(driver):
    login(driver); nav(driver, "services")
    assert "Manicure" in rows_text(driver, "servicesTable")

def test_hu05_buscar_servicio_sin_resultados(driver):
    login(driver); nav(driver, "services")
    driver.find_element(By.ID, "serviceSearch").send_keys("Servicio inexistente")
    assert "Aún no hay servicios registrados" in rows_text(driver, "servicesTable")

def test_hu05_busqueda_parcial_servicio(driver):
    login(driver); nav(driver, "services")
    driver.find_element(By.ID, "serviceSearch").send_keys("capilar")
    assert "Tratamiento capilar" in rows_text(driver, "servicesTable")

# ============ HU-06 Actualizar y eliminar servicios ============
def test_hu06_actualizar_servicio(driver):
    login(driver); nav(driver, "services")
    driver.find_element(By.CSS_SELECTOR, '#servicesTable button[data-edit="service"]').click()
    field(driver, "name").clear(); field(driver, "name").send_keys("Manicure Premium")
    save(driver)
    driver.wait.until(lambda d: "Manicure Premium" in rows_text(d, "servicesTable"))

def test_hu06_impedir_eliminar_servicio_con_cita_activa(driver):
    login(driver); create_client(driver); create_appointment(driver)
    nav(driver, "services")
    find_action_button(driver, "servicesTable", "data-delete", "service").click()
    alert_text = accept_alert(driver)
    assert "No puedes eliminar un servicio" in alert_text
    assert "Manicure" in rows_text(driver, "servicesTable")

def test_hu06_eliminar_servicio_sin_citas(driver):
    login(driver); nav(driver, "services")
    driver.execute_script("window.confirm = () => true")
    find_action_button(driver, "servicesTable", "data-delete", "service").click()
    driver.wait.until(lambda d: "Manicure" not in rows_text(d, "servicesTable"))
    assert "Corte de cabello" in rows_text(driver, "servicesTable")

# ============ HU-07 Agendar citas ============
def test_hu07_agendar_cita_camino_feliz(driver):
    login(driver); create_client(driver); create_appointment(driver)
    assert "Programada" in rows_text(driver, "appointmentsTable")

def test_hu07_rechazar_horario_duplicado(driver):
    login(driver); create_client(driver); create_appointment(driver)
    open_new(driver, "appointment")
    select_option(driver, "clientId", "Ana Pérez")
    select_option(driver, "serviceId", "Manicure")
    set_input(driver, "date", future_date())
    set_input(driver, "time", "10:30")
    save(driver)
    assert "Ya existe una cita" in driver.find_element(By.ID, "formError").text
    assert rows_text(driver, "appointmentsTable").count("Ana Pérez") == 1

def test_hu07_agendar_cita_en_horario_limite_valido(driver):
    login(driver); create_client(driver)
    create_appointment(driver, day=future_date(30), time="23:59")
    assert "23:59" in rows_text(driver, "appointmentsTable")

# ============ HU-08 Consultar citas ============
def test_hu08_consultar_citas_programadas(driver):
    login(driver); create_client(driver); create_appointment(driver)
    nav(driver, "appointments")
    assert "Ana Pérez" in rows_text(driver, "appointmentsTable")

def test_hu08_buscar_cita_sin_coincidencias(driver):
    login(driver); create_client(driver); create_appointment(driver)
    driver.find_element(By.ID, "appointmentSearch").send_keys("ClienteFantasma")
    assert "Aún no hay citas programadas" in rows_text(driver, "appointmentsTable")

def test_hu08_buscar_cita_por_servicio(driver):
    login(driver); create_client(driver); create_appointment(driver)
    driver.find_element(By.ID, "appointmentSearch").send_keys("Manicure")
    assert "Ana Pérez" in rows_text(driver, "appointmentsTable")

# ============ HU-09 Reprogramar citas ============
def test_hu09_reprogramar_fecha_y_hora(driver):
    login(driver); create_client(driver); create_appointment(driver)
    first_button(driver, "appointmentsTable", "data-reschedule").click()
    new_day = future_date(12)
    set_input(driver, "date", new_day)
    set_input(driver, "time", "14:15")
    save(driver)
    driver.wait.until(lambda d: "14:15" in rows_text(d, "appointmentsTable"))
    assert new_day in rows_text(driver, "appointmentsTable")

def test_hu09_rechazar_reprogramacion_a_horario_ocupado(driver):
    login(driver); create_client(driver); create_appointment(driver)
    # Segunda cita en otro horario el mismo día
    open_new(driver, "appointment")
    select_option(driver, "clientId", "Ana Pérez")
    select_option(driver, "serviceId", "Manicure")
    set_input(driver, "date", future_date())
    set_input(driver, "time", "11:30")
    save(driver)
    driver.wait.until(
        lambda d: rows_text(d, "appointmentsTable").count("Ana Pérez") == 2
    )
    buttons = driver.find_elements(By.CSS_SELECTOR, '#appointmentsTable button[data-reschedule]')
    buttons[1].click()
    set_input(driver, "time", "10:30")  # choca con la primera
    save(driver)
    assert "Ya existe una cita" in driver.find_element(By.ID, "formError").text

def test_hu09_reprogramar_a_hora_limite_valida(driver):
    login(driver); create_client(driver); create_appointment(driver)
    first_button(driver, "appointmentsTable", "data-reschedule").click()
    set_input(driver, "date", future_date(20))
    set_input(driver, "time", "23:59")
    save(driver)
    driver.wait.until(lambda d: "23:59" in rows_text(d, "appointmentsTable"))
    assert "Programada" in rows_text(driver, "appointmentsTable")

# ============ HU-10 Cancelar citas ============
def test_hu10_cancelar_cita_confirmando_accion(driver):
    login(driver); create_client(driver); create_appointment(driver)
    driver.execute_script("window.confirm = () => true")
    driver.find_element(By.CSS_SELECTOR, '#appointmentsTable button[data-cancel]').click()
    driver.wait.until(lambda d: "Cancelada" in rows_text(d, "appointmentsTable"))
    assert "Ana Pérez" in rows_text(driver, "appointmentsTable")

def test_hu10_conservar_cita_si_se_descarta_cancelacion(driver):
    login(driver); create_client(driver); create_appointment(driver)
    driver.execute_script("window.confirm = () => false")
    driver.find_element(By.CSS_SELECTOR, '#appointmentsTable button[data-cancel]').click()
    assert "Programada" in rows_text(driver, "appointmentsTable")

def test_hu10_cita_cancelada_no_cuenta_como_activa(driver):
    login(driver); create_client(driver); create_appointment(driver)
    driver.execute_script("window.confirm = () => true")
    driver.find_element(By.CSS_SELECTOR, '#appointmentsTable button[data-cancel]').click()
    driver.wait.until(lambda d: "Cancelada" in rows_text(d, "appointmentsTable"))
    nav(driver, "dashboard")
    driver.wait.until(
        lambda d: d.find_element(By.ID, "appointmentCount").text == "0"
    )