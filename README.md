# 🛡️ Auditoría de Red: VLAN Hopping (Switch Spoofing con Yersinia)

⚠️ **Disclaimer / Descargo de Responsabilidad**
This project was developed for educational and academic purposes only as part of a Cybersecurity degree. The purpose of this repository is to demonstrate network vulnerabilities and defense mechanisms in a controlled laboratory environment.
**Usage:** I am not responsible for any misuse or damage caused by this software. **Ethics:** Unauthorized access to networks or systems is illegal and unethical. Always perform these tests on equipment you own or have explicit permission to test.

**Este proyecto ha sido desarrollado únicamente con fines educativos y académicos como parte de mis estudios en Ciberseguridad.** El propósito de este repositorio es demostrar vulnerabilidades de red y mecanismos de defensa en un entorno de laboratorio controlado.
**Uso:** No me hago responsable del mal uso o de los daños causados por este software. **Ética:** El acceso no autorizado a redes o sistemas es ilegal y poco ético. Realiza siempre estas pruebas en equipos de tu propiedad o en aquellos donde tengas permiso explícito para realizar tests.

---

## 1. Objetivo del Script
Demostrar la vulnerabilidad de **Switch Spoofing** automatizando el uso de la herramienta **Yersinia** desde un entorno Python. El ataque busca engañar al switch mediante la inundación de tramas **DTP (Dynamic Trunking Protocol)** para forzar la creación de un enlace troncal y así saltar la segmentación de VLANs.


---

## 2. Escenario de Auditoría (Topología)
* **Atacante:** Kali Linux con Yersinia instalada.
* **Víctima:** Switch Cisco con puertos en modo por defecto (`Dynamic Auto/Desirable`).
* **Interfaz:** `eth0` conectada al puerto de acceso del switch.

| Dispositivo | Interfaz | Herramientas | Objetivo |
| :--- | :--- | :--- | :--- |
| **S1** | Et0/2 | Cisco IOS | Mantener Segmentación |
| **Kali Linux** | eth0 | Python + Yersinia | Forzar Enlace Trunk |

<img width="793" height="553" alt="Topologia" src="https://github.com/user-attachments/assets/b0e198f0-7664-428d-b632-bb48fad30405" />

---

## 3. Parámetros Usados
* **Herramienta de Inyección:** `yersinia` (Modo DTP Attack 1).
* **Filtro de Scapy:** `ether host 01:00:0c:cc:cc:cc` (Tráfico de protocolos de control de Cisco).
* **Interfaz de red:** `eth0`.

---

## 4. Requisitos
1. **Yersinia:** Debe estar instalada en el sistema (`sudo apt install yersinia`).
2. **Python 3.x y Scapy:** Para el monitoreo y automatización.
3. **Permisos de Root:** Necesarios para ejecutar Yersinia y capturar tráfico con Scapy.

---

## 5. Medidas de Mitigación
Para neutralizar ataques de Switch Spoofing y VLAN Hopping, se deben aplicar las siguientes configuraciones en los switches:
* **Puertos de Acceso Estáticos:** Configurar explícitamente `switchport mode access` en todos los puertos de usuario.
* **Desactivar DTP:** Ejecutar `switchport nonegotiate` para impedir que el puerto responda a tramas de negociación de trunk.
* **VLAN Nativa Segura:** Cambiar la VLAN nativa de la predeterminada (1) a una ID que no esté en uso.
* **Seguridad de Puertos:** Implementar Port-Security para limitar las direcciones MAC permitidas.

---

## 6. Capturas de Referencia
1. **Kali# nano hop.py** (Vista del código fuente).
<img width="906" height="593" alt="image" src="https://github.com/user-attachments/assets/008459ba-ce4f-4bdc-924b-2d94d64bf2a9" />

2. **Kali# sudo python3 hop.py** (Ejecución y monitoreo de tramas DTP).
   <img width="624" height="131" alt="2" src="https://github.com/user-attachments/assets/26dc7030-634b-4f71-ad28-80601b5f0533" />
   
3. **S1# show interfaces trunk** (Verificación del enlace troncal negociado por Yersinia post attack).
<img width="777" height="367" alt="1" src="https://github.com/user-attachments/assets/34d58929-bcfb-4ea8-8151-97cf0cf21591" />

---

## 7. Enlace al video

https://www.youtube.com/watch?v=k2rEJPfNvAw
