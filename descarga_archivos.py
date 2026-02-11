import time, threading, random

total_descargas = 0
lock = threading.Lock()

def descargar_archivo(nombre, tiempo):
    global total_descargas
    total_size = random.randint(50, 500)
    descargado = 0
    last_percent = -1

    print(f"Iniciando descarga de {nombre} (Tamaño: {total_size}MB)...")
    while descargado < total_size:
        chunk = random.randint(max(1, total_size // 20), max(1, total_size // 10))
        descargado = min(total_size, descargado + chunk)
        percent = descargado * 100 // total_size
        if percent != last_percent:
            print(f"Descargando {nombre} [{percent}%]")
            last_percent = percent
        time.sleep(tiempo / 10.0 * random.uniform(0.5, 1.5))
        
    print(f"Descarga de {nombre} completada (Tamaño: {total_size}MB).")
    with lock:
        total_descargas += 1

archivos = [("archivo1.zip", 5), ("archivo2.zip", 3), ("archivo3.zip", 4)]

hilos = []

for nombre, tiempo in archivos:
    hilo = threading.Thread(target=descargar_archivo, args=(nombre, tiempo))
    hilos.append(hilo)
    hilo.start()

for hilo in hilos:
    hilo.join()

print(f"Se descargaron {total_descargas} archivos en total.")