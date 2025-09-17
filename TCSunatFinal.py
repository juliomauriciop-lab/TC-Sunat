from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time
import re
import csv
import os
from datetime import datetime
#Instalar el web driver de edge https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/?form=MA13LH

# Ruta al WebDriver de Edge
service = Service("D:\msedgedriver.exe")  # Ajusta según tu sistema

# Opciones del navegador
options = webdriver.EdgeOptions()
options.use_chromium = True

# Iniciar navegador
driver = webdriver.Edge(service=service, options=options)

# Abrir la página de SUNAT
driver.get("https://e-consulta.sunat.gob.pe/cl-at-ittipcam/tcS01Alias")

# Esperar a que cargue el contenido dinámico
time.sleep(3)

# Buscar el elemento del día actual
try:
    hoy = driver.find_element(By.CLASS_NAME, "js-cal-option.today")
    texto = hoy.text
except Exception as e:
    print("❌ No se pudo encontrar el tipo de cambio del día:", e)
    driver.quit()
    exit()

# Cerrar el navegador
driver.quit()

# Extraer valores con expresiones regulares
compra = re.search(r"Compra\s+([\d.]+)", texto)
venta = re.search(r"Venta\s+([\d.]+)", texto)

if compra and venta:
    compra_valor = compra.group(1)
    venta_valor = venta.group(1)
    fecha = datetime.now().strftime("%Y-%m-%d")

    archivo_csv = fr'C:\TCDiario\Tipo_cambio_SUNAT.csv' #Cambiar la ruta
    es_nuevo = not os.path.exists(archivo_csv) or os.path.getsize(archivo_csv) == 0

    # Guardar en CSV en modo append
    with open(archivo_csv, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if es_nuevo:
            writer.writerow(["Fecha", "Compra", "Venta"])
        writer.writerow([fecha, compra_valor, venta_valor])

    print(f"✅ Fila agregada: {fecha} | Compra: {compra_valor} | Venta: {venta_valor}")
else:

    print("❌ No se encontraron los valores de compra/venta.")
