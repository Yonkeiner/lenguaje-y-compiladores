import os
import time
import subprocess

# 1. Generar 30 archivos de prueba
os.makedirs("pruebas", exist_ok=True)
for i in range(1, 31):
    with open(f"pruebas/iface_{i}.txt", "w") as f:
        f.write("auto lo\niface lo inet loopback\n")
        for j in range(i):
            f.write(f"allow-hotplug eth{j}\n")
            f.write(f"iface eth{j} inet static\n")
            f.write(f"  address 192.168.1.{j+10}\n")
            f.write("  netmask 255.255.255.0\n")

# 2. Medir tiempos
parsers = {
    "Python_Manual": ["python", "opciona.py"],
    "Python_PLY": ["python", "opcionb.py"]
}

print("--- INICIANDO EXPERIMENTO DE CARGA ---")
for nombre, cmd in parsers.items():
    print(f"\nEvaluando: {nombre}...")
    inicio = time.perf_counter()
    
    for i in range(1, 31):
        archivo = f"pruebas/iface_{i}.txt"
        # Ejecuta silenciosamente
        subprocess.run(cmd + [archivo], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
    fin = time.perf_counter()
    tiempo_total = fin - inicio
    print(f">>> Tiempo total de {nombre}: {tiempo_total:.4f} segundos")
    print(f">>> Tiempo promedio por archivo: {tiempo_total/30:.4f} segundos")

print("\n--- EXPERIMENTO FINALIZADO ---")
print("Anota estos tiempos para tu informe.")