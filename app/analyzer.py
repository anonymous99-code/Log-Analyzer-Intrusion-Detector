def analyze_log(log_path):
    alerts = []

    failed_attempts = {}

    try:
        with open(log_path, "r") as file:
            lines = file.readlines()

        for line in lines:

            if "FAILED LOGIN" in line:

                parts = line.strip().split()

                ip = parts[-1]

                failed_attempts[ip] = failed_attempts.get(ip, 0) + 1

        for ip, count in failed_attempts.items():

            if count >= 5:
                alerts.append(
                    f"Possible brute-force attack from {ip} ({count} failed attempts)"
                )

    except Exception as e:
        alerts.append(f"Error reading log: {e}")

    return alerts