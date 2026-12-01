# Day 1 — attempt before opening solutions

1. Train and serialize the review model. Load it in a new process and assert that inference leaves parameters unchanged.
2. Build a rules baseline. Compare on at least eight prewritten held-out reviews, including negation, conflicting sentiment and unknown vocabulary.
3. Manually calculate both log scores for “cold food” and match the implementation to 1e-9.
4. Use the local FastAPI API. Verify blank, oversized, invalid-type and unknown-token behavior.
5. Estimate 1B-parameter raw weight storage at 4, 8 and 16 bits, identify overheads, and threat-model automated restaurant replies.

Record attempted code, observed results and limitations. Do not infer production quality from the toy data.
