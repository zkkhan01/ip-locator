import requests
import ipaddress

def get_geolocation(ip):
   
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}", timeout=5)
        data = response.json()
        if data['status'] == 'success':
            return data
        else:
            return {"query": ip, "status": "fail", "message": data.get("message", "Unknown error")}
    except requests.RequestException as e:
        return {"query": ip, "status": "error", "message": str(e)}

def pretty_print(info):
    if info['status'] == 'success':
        print(f"IP: {info['query']}")
        print(f"Country: {info.get('country', 'N/A')}")
        print(f"Region: {info.get('regionName', 'N/A')}")
        print(f"City: {info.get('city', 'N/A')}")
        print(f"ISP: {info.get('isp', 'N/A')}")
        print(f"Latitude: {info.get('lat', 'N/A')}")
        print(f"Longitude: {info.get('lon', 'N/A')}")
    else:
        print(f"IP: {info['query']}")
        print(f"Status: {info['status']}")
        print(f"Message: {info.get('message', 'No additional information')}")

if __name__ == "__main__":
    ip = input("Enter IP address: ").strip()
    info = get_geolocation(ip)
    pretty_print(info)
