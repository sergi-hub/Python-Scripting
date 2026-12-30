# python-scripting

Colección de herramientas de **seguridad ofensiva escritas en Python** que he ido
desarrollando mientras aprendía pentesting y redes. El objetivo es practicar los
conceptos (sniffing, spoofing, escaneo, post-explotación, C2…) implementándolos
desde cero en lugar de usar solo herramientas ya hechas.

> ⚠️ **Aviso legal y ético**
>
> Este material es **exclusivamente educativo**. Está pensado para usarse en
> laboratorios propios, máquinas virtuales o entornos en los que tengas
> **autorización explícita por escrito**. Usar estas herramientas contra
> sistemas, redes o personas sin permiso es **ilegal** y es responsabilidad
> exclusiva de quien lo haga. El autor no se hace responsable del mal uso.

## Contenido

### Escaneo y reconocimiento
| Script | Descripción |
|--------|-------------|
| `scanner.py` | Descubrimiento de hosts activos en una red mediante ICMP (ping sweep), multihilo. |
| `port_scanner.py` | Escáner de puertos TCP rápido y multihilo. |
| `arp_scanner.py` | Descubrimiento de equipos en la red local mediante peticiones ARP. |

### Man-in-the-Middle y sniffing
| Script | Descripción |
|--------|-------------|
| `arp_spoof.py` | ARP spoofing para posicionarse como intermediario (MITM). |
| `macchanger.py` | Cambia la dirección MAC de una interfaz de red. |
| `dns_sniffer.py` | Captura las consultas DNS que circulan por la red. |
| `dns_spoofing.py` | Envenenamiento de respuestas DNS usando NetfilterQueue. |
| `http_sniffer.py` | Captura URLs visitadas y posibles credenciales en tráfico HTTP. |
| `http_spoofing.py` | Intercepta y muestra peticiones/respuestas HTTP. |
| `image_sniffer.py` | Addon de mitmproxy que extrae las imágenes del tráfico interceptado. |
| `mitmproxy/https_sniffer.py` | Addon de mitmproxy para inspeccionar tráfico HTTPS. |

### Post-explotación y C2
| Script | Descripción |
|--------|-------------|
| `keylogger/` | Keylogger basado en `pynput`. |
| `backdoor/listener.py` | Servidor/listener de un C2 sencillo con reporte por correo. |
| `malware/backdoor.py` | Cliente de reverse shell que se conecta al listener. |
| `malware/malware.py` | PoC de exfiltración de credenciales de Firefox. |
| `fs/` | *Forward shell* sobre una webshell PHP (`forwardshell.py` + `index.php` + `Dockerfile`). |

## Requisitos

- Python 3.11+
- Linux (varios scripts usan `scapy`, `netfilterqueue`, `ifconfig` y nombres de
  interfaz como `ens33`; ajústalos a tu entorno).
- Dependencias principales: `scapy`, `netfilterqueue`, `pynput`, `termcolor`, `requests`, `mitmproxy`.

```bash
python3 -m venv venv
source venv/bin/activate
pip install scapy netfilterqueue pynput termcolor requests mitmproxy
```

Muchos de los scripts de red requieren privilegios de **root** para capturar o
inyectar paquetes.

> Nota: los scripts usan direcciones IP e interfaces de mi entorno de laboratorio
> (por ejemplo `192.168.x.x` o `ens33`). Cámbialas por las tuyas antes de ejecutarlos.

## Créditos

- `malware/firefox_decrypt.py` es una herramienta de terceros
  ([firefox_decrypt](https://github.com/unode/firefox_decrypt), licencia GPLv3),
  incluida aquí para el PoC de post-explotación.

## Licencia

Proyecto con fines educativos. Úsalo bajo tu propia responsabilidad.
