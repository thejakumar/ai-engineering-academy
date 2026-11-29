# Academy module 32: Efficient inference
# A local assistant running under limited memory and latency budgets
tokens,rate=240,40
assert tokens/rate==6
print('Steady-state decode seconds:',tokens/rate)
for bits in [32,16,8]: print('Raw bytes for 1000 values:',bits,1000*bits//8)
for batch in [1,4,8]:
    service_ms=20+5*batch
    print('Toy batch:',batch,'throughput/s:',1000*batch/service_ms,'service latency ms:',service_ms)
print('Simulated timings exclude prefill, queueing and real hardware effects.')
