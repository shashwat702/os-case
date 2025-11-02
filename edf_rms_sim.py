
# edf_rms_sim.py
# Simple EDF & RMS simulator for periodic tasks (single-core).
# Usage: python3 edf_rms_sim.py
import heapq
from dataclasses import dataclass, field

@dataclass(order=True)
class Job:
    deadline: int
    release: int = field(compare=False)
    remaining: int = field(compare=False)
    id: str = field(compare=False)

def generate_jobs(tasks, hyperperiod):
    jobs = []
    for t in tasks:
        for r in range(0, hyperperiod, t['period']):
            jobs.append(Job(deadline=r+t.get('deadline', t['period']), release=r, remaining=t['wcet'], id=t['id']))
    return sorted(jobs, key=lambda j: j.release)

def simulate_edf(tasks, T):
    jobs = generate_jobs(tasks, T)
    time = 0; i=0; ready=[]
    timeline=[]
    while time < T:
        while i < len(jobs) and jobs[i].release <= time:
            heapq.heappush(ready, jobs[i]); i+=1
        if ready:
            job = heapq.heappop(ready)
            job.remaining -= 1
            timeline.append((time, job.id))
            time += 1
            if job.remaining>0:
                heapq.heappush(ready, job)
        else:
            timeline.append((time,'idle')); time+=1
    return timeline

if __name__=='__main__':
    tasks = [{'id':'T1','period':5,'wcet':1},{'id':'T2','period':10,'wcet':2},{'id':'T3','period':20,'wcet':4}]
    sched = simulate_edf(tasks, 100)
    for t in sched[:60]:
        print(t)
