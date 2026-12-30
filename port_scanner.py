from termcolor import colored
import argparse
from concurrent.futures import ThreadPoolExecutor
import socket
import signal
import sys

open_sockets = []

def def_handler(sig, frame):
    print(colored(f"\n[!] Saliendo del programa...", 'red'))

    for socket in open_sockets:
        socket.close()

    sys.exit(1)

signal.signal(signal.SIGINT, def_handler) # Ctrl+C

def get_arguments():
    parser = argparse.ArgumentParser(description='Fast TCP Port Scanner')
    parser.add_argument("-t", "--target", dest="target", required=True, help="Victim target to scan (Ex: -t 192.168.1.1)")
    parser.add_argument("-p", "--port", dest="port", required=True, help="Port range to scan (Ex: -p 1-100) or (Ex: -p 1,5,10,80)")
    options = parser.parse_args()

    return options.target, options.port

def create_socket():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.2)

    open_sockets.append(s)

    return s

def port_scanner(port, host):

    s = create_socket()

    try:
        s.connect((host, port))
        #s.sendall(b"GET / HTTP/1.0\r\n\r\n")
        #response = s.recv(1024)
        #response = response.decode(errors='ignore').split('\n')

        print(colored(f"\n[+] El puerto {port} está abierto", 'green'))

        #if response:

         #   for line in response:
          #      print(colored(f"{line}", 'grey'))

    except (socket.timeout, ConnectionRefusedError):
        s.close()

    finally:
        s.close()

def scan_ports(ports, target):

    with ThreadPoolExecutor(max_workers=100) as executor: #limitacion de hilos en paralelo
        executor.map(lambda port: port_scanner(port, target), ports)

def parse_ports(ports_str):

    if '-' in ports_str:
        start, end = map(int, ports_str.split('-'))
        return range(start, end+1)
    elif ',' in ports_str:
        return map(int, ports_str.split(','))
    else:
        return (int(ports_str),)

def main():

    target, ports_str = get_arguments() #IP target
    ports = parse_ports(ports_str)
    scan_ports(ports, target)


if __name__ == '__main__':
    main()
