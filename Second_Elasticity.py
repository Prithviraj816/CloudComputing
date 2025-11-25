import threading, queue, time, random

q = queue.Queue()
workers = []

def w(id):
    while True:
        t = q.get()
        if t is None: break
        time.sleep(t)
        print("Worker", id, "done.")
        q.task_done()

def add():
    id = len(workers) + 1
    t = threading.Thread(target=w, args=(id,), daemon=True)
    t.start()
    workers.append(t)
    print("Added worker", id)

# start with 2 workers
add(); add()

# simulate load and elasticity
for s in range(15):
    load = 1 + (s // 5) * 2      # workload increases over time
    for _ in range(load):
        q.put(random.uniform(0.1, 0.3))

    print("Time", s, "Queue", q.qsize(), "Workers", len(workers))

    # simple elasticity rule
    if q.qsize() > len(workers) * 3 and len(workers) < 8:
        add()

    time.sleep(1)

q.join()
for _ in workers: q.put(None)
time.sleep(1)
