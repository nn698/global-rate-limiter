import threading
import requests

URL = "http://127.0.0.1:5000/?algorithm=fixed&client=clientA"

results = []


def send_request():
    response = requests.get(URL)
    results.append(response.status_code)


threads = []

# Send 20 requests at almost the same time
for _ in range(20):
    thread = threading.Thread(target=send_request)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

allowed = results.count(200)
blocked = results.count(429)

print("=" * 40)
print("RACE CONDITION TEST")
print("=" * 40)
print(f"Allowed: {allowed}")
print(f"Blocked: {blocked}")
print("=" * 40)