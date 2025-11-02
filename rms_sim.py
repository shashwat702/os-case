
# rms_sim.py
# Simple Rate Monotonic Scheduler Simulation

tasks = [
    {"id":"T1","period":5,"wcet":1},
    {"id":"T2","period":10,"wcet":1},
    {"id":"T3","period":20,"wcet":2}
]

# RM priority = lower period => higher priority

timeline = []
for t in range(0,50):
    runnable = [tsk for tsk in tasks if t % tsk["period"]==0]
    if runnable:
        # choose min period
        job = min(runnable, key=lambda x: x["period"])
        timeline.append((t,job["id"]))
    else:
        timeline.append((t,"idle"))

for i in timeline:
    print(i)
