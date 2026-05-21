import requests

def get_ip_info(ip):

    try:

        url = f"http://ip-api.com/json/{ip}"

        response = requests.get(url, timeout=5)

        data = response.json()

        if data["status"] == "success":

            return {
                "country": data.get("country", "Unknown"),
                "city": data.get("city", "Unknown"),
                "isp": data.get("isp", "Unknown")
            }

    except:
        pass

    return {
        "country": "Unknown",
        "city": "Unknown",
        "isp": "Unknown"
    }