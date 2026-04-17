import requests
import sys

def verify():
    base_url = "http://localhost:8000"
    urls = [
        "/",
        "/search/?q=黄山",
        "/accounts/login/",
    ]
    
    print("Checking server status...")
    try:
        for path in urls:
            url = base_url + path
            resp = requests.get(url)
            print(f"GET {url} -> Status: {resp.status_code}")
            if resp.status_code == 200:
                print(f"  Title: {resp.text.split('<title>')[1].split('</title>')[0] if '<title>' in resp.text else 'No title'}")
            else:
                print(f"  Failed!")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to server. Is it running?")
        sys.exit(1)

if __name__ == "__main__":
    verify()
