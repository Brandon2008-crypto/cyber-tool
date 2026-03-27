import socket
import os

def resolve_dns(target):
    try:
        ip = socket.gethostbyname(target)
        print(f"[+] IP : {ip}")
    except:
        print("Erreur DNS")

def ping_target(target):
    print("Ping en cours...")
    os.system(f"ping {target}")

def scan_ports(target):
    try:
        target_ip = socket.gethostbyname(target)
    except:
        print("Erreur cible")
        return

    print(f"Scan de {target_ip}...\n")

    for port in range(1, 1025):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        result = sock.connect_ex((target_ip, port))

        if result == 0:
            print(f"[OUVERT] Port {port}")

        sock.close()

    print("\nScan terminé 🚀")