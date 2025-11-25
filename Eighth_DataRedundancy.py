# replicate.py
import os, shutil

# create 3 storage nodes (folders)
nodes = ["node1", "node2", "node3"]
for n in nodes:
    if not os.path.exists(n):
        os.mkdir(n)

# create a sample file
with open("data.txt", "w") as f:
    f.write("This is sample data for replication.")

# replicate file to each node
for n in nodes:
    shutil.copy("data.txt", n + "/data.txt")
    print("Replicated file to", n)

print("Replication completed.")
