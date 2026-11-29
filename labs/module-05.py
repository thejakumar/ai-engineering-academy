# Academy module 5: Probability
# A cybersecurity team interpreting suspicious-login alerts
import numpy as np
prior, sensitivity, fpr = 0.01, 0.90, 0.05
posterior=prior*sensitivity/(prior*sensitivity+(1-prior)*fpr)
rng=np.random.default_rng(42)
malicious=rng.random(1000000)<prior
signal=rng.random(len(malicious))<np.where(malicious,sensitivity,fpr)
observed=malicious[signal].mean()
assert abs(observed-posterior)<0.02
print('Analytical posterior:',posterior,'Simulated:',observed)
