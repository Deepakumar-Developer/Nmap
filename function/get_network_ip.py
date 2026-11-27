from .init import ipaddress

def ipAddr(ip):

    try:
        network = ipaddress.ip_interface(ip).network

        print("\nNetwork Information")
        print("-" * 40)
        print("Network Address :", network.network_address)
        print("Broadcast       :", network.broadcast_address)
        print("Subnet Mask     :", network.netmask)
        print("Total IPs       :", network.num_addresses)

        return network.hosts()

    except ValueError as e:
        raise ValueError("Invalid IP/Subnet:", e)