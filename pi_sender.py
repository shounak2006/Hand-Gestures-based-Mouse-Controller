import requests

PI_IP = "10.145.156.247"  # Your Raspberry Pi IP

def send(cmd):
    url = f"http://{PI_IP}:5001/command"
    try:
        requests.post(url, json={"cmd": cmd})
    except Exception as e:
        print("Error sending:", e)
