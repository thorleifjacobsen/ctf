import requests, random
from concurrent.futures import ThreadPoolExecutor, as_completed
import json

URL = "https://868cea227fbbdedd.julec.tf/api/autentisering/logginn"

def send(i: int):
    payload = {
        "epost": f"user@email.com",
        "passord": "password"
    }
    r = requests.post(URL, json=payload, timeout=10)
    return i, r.status_code, r.text.strip()

knownId = []
with ThreadPoolExecutor(max_workers=20) as ex:
    futures = [ex.submit(send, i) for i in range(10)]
    for f in as_completed(futures):
        i, code, body = f.result()
        body = json.loads(body)
        id = body.get("forespørselsId")
        if id in knownId:
            print("DUPLIKAT ID FUNNET!", id)
        knownId.append(id)
        print(i, code, body)    
