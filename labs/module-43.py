# Academy module 43: Distributed AI systems
# An inference service separating interactive and batch jobs
from collections import deque
queue=deque();accepted=0;rejected=0;completed=0
for _ in range(5):
    for job in range(8):
        if len(queue)<10: queue.append(job);accepted+=1
        else: rejected+=1
    for _ in range(min(5,len(queue))): queue.popleft();completed+=1
assert accepted==completed+len(queue)
assert len(queue)<=10 and rejected>0
print('Accepted:',accepted,'Completed:',completed,'Queued:',len(queue),'Rejected:',rejected)
print('Ideal 1GB transfer at 100MB/s:',1000/100,'seconds')
