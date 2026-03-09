import requests

sites = input("Website URL: ").split(',')

for s in sites:
    s = s.strip()
    if not s.startswith("http"):
        s = "https://"+ s

    try:
        res = requests.get(s, timeout=10)
        if res.status_code==200:
            print(f"{s} Online")
        else:
            print(f"{s} online status code {res.status_code}")
    except requests.exceptions.RequestException:
        print(f"{s} down")