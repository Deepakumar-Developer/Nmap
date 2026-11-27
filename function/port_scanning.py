from .init import socket, ThreadPoolExecutor, as_completed

def scan_port(ip, port):

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((str(ip), port))

        if result == 0:
            return port, "OPEN"

        return port, "CLOSED"

    except Exception:
        return port, "ERROR"

    finally:
        sock.close()


def port_scanner(ip, max_threads=100):

    open_ports = []

    print(f"\nScanning: {ip}")
    print("-" * 40)

    with ThreadPoolExecutor(max_workers=max_threads) as executor:

        futures = [
            executor.submit(scan_port, ip, port)
            for port in range(1, 1025)
        ]

        for future in as_completed(futures):

            port, status = future.result()

            if status == "OPEN":
                print(f"Port {port:<6} : OPEN")
                open_ports.append(port)

    return sorted(open_ports)
