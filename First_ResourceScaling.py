from multiprocessing import Pool
from time import perf_counter

def work(size):
    s = 0
    for i in range(1, size):
        s += i*i
    return s

def run_horizontal(total_tasks=16, size=150000, workers_list=(1,2,4)):
    print("Horizontal scaling:")
    for w in workers_list:
        t0 = perf_counter()
        with Pool(w) as p:
            p.map(work, [size] * total_tasks)
        t = perf_counter() - t0
        print("Workers =", w, "Time =", round(t, 2), "seconds")
    print()

def run_vertical(total_tasks=16, base_size=150000, power_list=(1,2,4)):
    print("Vertical scaling:")
    for power in power_list:
        size = max(1000, base_size // power)
        t0 = perf_counter()
        for _ in range(total_tasks):
            work(size)
        t = perf_counter() - t0
        print("Power =", power, "Size =", size, "Time =", round(t, 2), "seconds")
    print()

if __name__ == "__main__":
    run_horizontal(total_tasks=12, size=120000, workers_list=(1,2,4))
    run_vertical(total_tasks=12, base_size=120000, power_list=(1,2,4))
