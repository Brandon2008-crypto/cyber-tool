import socket
import os
from utils import scan_ports, resolve_dns, ping_target

def menu():
    print("""
==============================
   CYBER TOOL PRO 🔐
==============================
1. Scanner les ports
2. Résoudre DNS
3. Ping une machine
4. Quitter
""")

while True:
    menu()
    choice = input("Choix : ")

    if choice == "1":
        target = input("Cible (IP ou site) : ")
        scan_ports(target)

    elif choice == "2":
        target = input("Nom de domaine : ")
        resolve_dns(target)

    elif choice == "3":
        target = input("Cible : ")
        ping_target(target)

    elif choice == "4":
        print("Bye 👋")
        break

    else:
        print("Choix invalide")