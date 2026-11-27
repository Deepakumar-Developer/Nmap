from function.validate_ip import *
from function.get_network_ip import ipAddr
from function.send_ping import check_ping
from function.get_device_details import get_device_details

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
    
if __name__ == "__main__":
    main()