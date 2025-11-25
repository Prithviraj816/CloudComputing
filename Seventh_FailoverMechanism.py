# failover.py
import random, time

def serve(name, r):
    # simulate success most of the time (90%)
    ok = random.random() < 0.9
    if ok:
        print("Request", r, "served by", name)
        return True
    else:
        print("Request", r, "failed on", name)
        return False

primary_up = True
backup_up = True

for r in range(1, 21):
    # randomly bring primary down or recover it
    if random.random() < 0.08:
        primary_up = not primary_up
        print("Primary state changed. Up =", primary_up)
    # randomly bring backup down or recover it (less likely)
    if random.random() < 0.03:
        backup_up = not backup_up
        print("Backup state changed. Up =", backup_up)

    if primary_up:
        if not serve("Primary", r):
            # failover to backup
            if backup_up:
                serve("Backup", r)
            else:
                print("Request", r, "dropped: no available instance")
    else:
        # primary down => send to backup if available
        if backup_up:
            serve("Backup", r)
        else:
            print("Request", r, "dropped: both down")

    time.sleep(0.3)
