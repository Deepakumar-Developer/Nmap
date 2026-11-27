from .init import subprocess, ThreadPoolExecutor, as_completed, platform

def ping_ip(ip):

    os_type = platform.system().lower()

    if os_type == "windows":
        command = ["ping", "-n", "1", "-w", "1000", str(ip)]
    else:
        command = ["ping", "-c", "1", "-W", "1", str(ip)]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=3
        )

        if result.returncode == 0:
            return str(ip), "REACHABLE"

        return str(ip), "NOT REACHABLE"

    except subprocess.TimeoutExpired:
        return str(ip), "TIMEOUT"


def check_ping(ips, max_threads=50):

    reachable = []
    unreachable = []

    print("\nMULTITHREADED PING SCAN")
    print("-" * 45)

    with ThreadPoolExecutor(max_workers=max_threads) as executor:

        futures = {
            executor.submit(ping_ip, ip): ip
            for ip in ips
        }

        for future in as_completed(futures):

            ip, status = future.result()

            if status == "REACHABLE":
                reachable.append(ip)
                print(f"{ip:<18} : {status}")
            else:
                unreachable.append(ip)

    print("-" * 45)
    print("Total IPs     :", len(list(ips)))
    print("Reachable     :", len(reachable))
    print("Not Reachable :", len(unreachable))

    return reachable

