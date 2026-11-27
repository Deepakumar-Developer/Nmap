
# NMAP

A Python-based network scanning tool designed to discover active devices, scan TCP ports, and identify network services without depending on Nmap.

## 🚀 Features

- **IP Validation:** Validate IPv4 addresses and CIDR notation.
- **Subnet Calculator:** Calculate network address, broadcast address, subnet mask, and available host IPs.
- **Network Discovery:** Identify reachable devices using ICMP ping.
- **Multithreaded Scanning:** Scan multiple IP addresses simultaneously using Python ThreadPoolExecutor.
- **Port Scanning:** Identify open TCP ports using Python Socket.
- **Service Detection:** Identify common network services using port mapping and protocol responses.
- **Banner Grabbing:** Collect available service response banners.
- **Device Information:** Collect IP address, hostname, and MAC address where available.

## 🛠️ Technologies Used

- Python
- Socket
- IP Address
- Subprocess
- ThreadPoolExecutor
- Platform
- Regular Expressions

## 📂 Project Structure

```text
Nmap/
│
├── app.py
├── function/
│      ├── get_device_details.py
│      ├── get_network_ip.py
│      ├── init.py
│      ├── port_scanning.py
│      ├── send_ping.py
│      ├── service_detection.py
│      └── validate_ip.py
├── README.md
└── .gitignore
```

## ⚙️ Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd Nmap
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Ubuntu/Linux:**
```bash
source venv/bin/activate
```

## ▶️ Usage

Run the application:

```bash
python app.py
```

Enter an IP address with CIDR notation:

```text
192.168.0.1/24
```

The application will:

1. Validate the IP and CIDR.
2. Calculate the subnet range.
3. Discover reachable devices.
4. Scan open TCP ports.
5. Detect available network services.
6. Display device information and scan results.

## 📊 Example Output

```text
NETWORK SCANNER REPORT

Network Address : 192.168.0.0
Subnet Mask     : 255.255.255.0
Broadcast       : 192.168.0.255

DEVICE DISCOVERY
192.168.0.1 : REACHABLE
192.168.0.2 : NOT REACHABLE

PORT SCANNING
192.168.0.1
22/tcp : OPEN
80/tcp : OPEN
443/tcp : OPEN

SERVICE DETECTION
22  : SSH
80  : HTTP
443 : HTTPS
```

*Note: Sample output only.*

## 🔮 Future Improvements

- UDP port scanning
- Advanced service fingerprinting
- Operating system detection
- MAC vendor identification
- JSON and CSV report generation
- Graphical User Interface (GUI)
- Real-time scan progress monitoring

## ⚠️ Disclaimer

This project is developed for educational purposes and authorized network testing.

Scan only networks and devices that you own or have explicit permission to assess.

---

