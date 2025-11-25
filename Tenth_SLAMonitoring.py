# sla_monitor.py
# requires: pip install requests

import requests, time

endpoints = [
    ("https://www.google.com", 300),    # (url, threshold_ms)
    ("https://httpbin.org/delay/1", 1200),
    ("https://httpbin.org/status/200", 300)
]

def check_once():
    for url, thr in endpoints:
        t0 = time.perf_counter()
        try:
            r = requests.get(url, timeout=5)
            elapsed_ms = int((time.perf_counter() - t0) * 1000)
            status = "OK" if elapsed_ms <= thr and r.status_code == 200 else "VIOLATION"
            print("URL:", url)
            print(" Status code:", r.status_code)
            print(" Response time (ms):", elapsed_ms)
            print(" Threshold (ms):", thr)
            print(" Result:", status)
        except Exception as e:
            print("URL:", url)
            print(" Error:", e)
            print(" Result: VIOLATION")
        print("----")

if __name__ == "__main__":
    # run 3 checks with 5 seconds between them
    for i in range(3):
        print("Check number", i+1)
        check_once()
        if i < 2:
            time.sleep(5)
