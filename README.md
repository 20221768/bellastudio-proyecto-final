# Bella Studio – Proyecto final de Programación III

**Estudiante:** Joseph López  
**Matrícula:** 20221768  
**Proyecto:** Bella Studio – Gestión de salón de belleza

## 1. Requisitos
- Windows 10/11
- Python 3.10 o superior
- Google Chrome actualizado
- ChromeDriver compatible (Selenium Manager intenta resolverlo automáticamente)

## 2. Instalar
Abrir PowerShell en esta carpeta:

```powershell
python -m venv .venv
(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& .\.venv\Scripts\Activate.ps1)
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Iniciar la aplicación
En una primera terminal, desde la carpeta del proyecto:

```powershell
python -m http.server 8000
```

Abrir `http://127.0.0.1:8000/index.html`.

Credenciales de demostración:
- Correo: `admin@bellastudio.test`
- Contraseña: `BellaStudio123`

## 4. Ejecutar las pruebas automatizadas
Mantener el servidor activo. En una segunda terminal:

```powershell
cd C:\Users\UserGPC\Desktop\TareaPruebaSalon
.\.venv\Scripts\Activate.ps1
pytest -v -s --html=reporte_bellastudio.html --self-contained-html
```

La ejecución es visible en Chrome. Para ejecutar sin interfaz, descomentar `--headless=new` en `tests/conftest.py`.

## 5. Cobertura
Se incluyen 30 escenarios automatizados (tres por cada una de las diez historias de usuario):
- HU-01 a HU-03: clientes.
- HU-04 a HU-06: servicios.
- HU-07 a HU-10: citas.

Cada escenario guarda una captura PNG en `evidencias/`, con sufijo `PASSED` o `FAILED`. El reporte HTML se genera en la raíz del proyecto.

## 6. Consideraciones importantes
- La aplicación utiliza `localStorage` y `sessionStorage` del navegador; las pruebas limpian ambos espacios antes de cada escenario.
- Los servicios de demostración se precargan automáticamente.
- Las capturas y el reporte se generan al ejecutar las pruebas; no se incluyen resultados ficticios.
- El acceso es demostrativo y no debe utilizarse como sistema de autenticación de producción.
- Las pruebas dependen de que el servidor local esté activo en el puerto 8000.

## 7. Estructura
```text
BellaStudio_Proyecto_Completo/
├── index.html
├── styles.css
├── app.js
├── requirements.txt
├── pytest.ini
├── README.md
├── tests/
│   ├── conftest.py
│   ├── helpers.py
│   └── test_bellastudio.py
└── evidencias/
```
