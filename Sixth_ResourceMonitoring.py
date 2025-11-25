# monitor.py
# requires: pip install psutil

import psutil, time

for i in range(10):
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    print("CPU:", cpu, "%")
    print("Memory:", mem, "%")
    print("Disk:", disk, "%")
    print("----")
    time.sleep(1)
