
# event_triggered_task.py

import time
import random

def event_task():
    while True:
        event = random.choice([True, False])
        if event:
            print("Event! Running event triggered handler")
            time.sleep(0.01)
        time.sleep(0.01)

if __name__=="__main__":
    event_task()
