import time
from app.geoip import get_ip_info

failed_attempts = {}
alerts = []

def analyze_line(line):

    if "FAILED LOGIN" in line:

        parts = line.split()

        ip = parts[-1]

        failed_attempts[ip] = failed_attempts.get(ip, 0) + 1

        count = failed_attempts[ip]

        alerts.append(
            f"Failed login from {ip} ({count} attempts)"
        )

        if count >= 5:

            info = get_ip_info(ip)

            alerts.append(
        f"🚨 Brute-force attack from {ip} | "
        f"{info['country']}, {info['city']}"
    )


def monitor_logs(log_path, callback):

    with open(log_path, "r") as file:

        file.seek(0, 2)

        while True:

            line = file.readline()

            if not line:
                time.sleep(1)
                continue

            analyze_line(line.strip())

            callback(
                failed_attempts,
                alerts[-10:]
            )