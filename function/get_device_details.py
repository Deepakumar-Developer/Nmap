from .init import socket, subprocess, platform, re

def get_hostname(ip):
    try:
        return socket.gethostbyaddr(str(ip))[0]
    except socket.herror:
        return "Unknown"


def get_mac(ip):

    os_type = platform.system().lower()

    try:
        if os_type == "windows":
            result = subprocess.check_output(
                ["arp", "-a", str(ip)],
                text=True
            )
        else:
            result = subprocess.check_output(
                ["ip", "neigh", "show", str(ip)],
                text=True
            )

        match = re.search(
            r"([0-9a-fA-F]{2}[:-]){5}[0-9a-fA-F]{2}",
            result
        )

        if match:
            return match.group(0)

    except Exception:
        pass

    return "Unknown"


def get_device_details(ip):

    print(f"\n{'=' * 60}")
    print(f"Device Information: {ip}")
    print("-" * 60)

    hostname = get_hostname(ip)
    mac = get_mac(ip)

    print("IP Address :", ip)
    print("Hostname   :", hostname)
    print("MAC Address:", mac)
