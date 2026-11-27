from function.validate_ip import *
from function.get_network_ip import ipAddr
from function.send_ping import check_ping
from function.get_device_details import get_device_details
from function.port_scanning import port_scanner
from function.service_detection import detect_service

def main():
    print("Enter the ip with CIDR(e.g 192.168.x.x/xx): ")
    ip = input()

    if '/' not in ip:
        raise ValueError("Missing CIDR")

    if not validCIDR(ip.split('/')[1]): # Subnet
        raise ValueError("Invalid CIDR")
    if not validIP(ip.split('/')[0]): # IP
        raise ValueError("Invalid IP Address")

    ips = ipAddr(ip)

    reachable = check_ping(ips)

    for ip in reachable:
        get_device_details(ip)

        open_ports = port_scanner(ip)

        print("\nSERVICE DETECTION REPORT")
        print("-" * 40)

        for port in open_ports:

            details = detect_service(ip, port)

            print("Port    :", details["port"])
            print("Service :", details["service"])
            print("Banner  :", details["banner"])
            print("-" * 40)
    
if __name__ == "__main__":
    main()