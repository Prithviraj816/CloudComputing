# load_balancer.py
import random

def round_robin(servers, requests):
    print("Round Robin:")
    i = 0
    for r in range(requests):
        s = servers[i % len(servers)]
        print("Request", r, "-> Server", s)
        i += 1
    print()

def least_connection(servers, requests):
    print("Least Connections:")
    con = {s: 0 for s in servers}

    for r in range(requests):
        s = min(con, key=con.get)   # choose server with least active connections
        con[s] += 1                 # simulate adding a connection
        print("Request", r, "-> Server", s)

        # randomly finish some connections
        for k in con:
            if con[k] > 0 and random.random() < 0.3:
                con[k] -= 1

    print("Final connections:", con)

servers = ["S1", "S2", "S3"]
round_robin(servers, 10)
least_connection(servers, 10)
