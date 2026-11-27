
import socket

def detect_service(ip, port):

    service_names = {
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        143: "IMAP",
        443: "HTTPS",
        445: "SMB",
        3306: "MySQL",
        3389: "RDP",
        5432: "PostgreSQL",
        8080: "HTTP-Proxy"
    }

    service = service_names.get(port, "Unknown")

    banner = "Not available"

    try:
        with socket.create_connection(
            (str(ip), port), timeout=2
        ) as sock:

            sock.settimeout(2)

            # Request an HTTP response
            if port in (80, 8080):
                sock.sendall(
                    b"HEAD / HTTP/1.0\r\nHost: localhost\r\n\r\n"
                )

            # Read service banner
            response = sock.recv(1024)

            if response:
                banner = response.decode(
                    "utf-8", errors="replace"
                ).strip()

    except (OSError, socket.timeout):
        pass

    return {
        "port": port,
        "service": service,
        "banner": banner
    }
