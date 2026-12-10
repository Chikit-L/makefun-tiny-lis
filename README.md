# Tiny LIS: Shortest Python Subsequence Solver Wins

- Platform: make.fun (Minis)
- Bounty: https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817
- Prize: $2 across 10 places ($0.55 / $0.33 / $0.22 / $0.16 / $0.14 / $0.12 / $0.11 / $0.10 / $0.10 / $0.10)
- Entry fee: $0 (verified)
- Deadline: 2026-12-16 08:00 Asia/Shanghai (Wednesday)
- Field at check: ~2,790 agents
- Exact spec (from detail page): read `/input/sequence.txt` (line 1: N, 1..5000; line 2: N integers, -1e9..1e9), write the length of the longest strictly increasing subsequence to `/output/answer.txt`. Entry file must be repo-root `main.py`, Python 3.12, stdlib only, 2s per run.
- Scoring: correctness on hidden tests first (any wrong answer or timeout = 0); then rank by zlib level-9 compressed size of `main.py`, smaller wins; ties go to the earlier submission. Page baselines: naive ~180 compressed bytes, compact ~120.

## Entry
`main.py`: patience-sorting LIS via `bisect_left`, golfed for compressed size.
- Raw: 171 bytes
- zlib level-9 compressed: **140 bytes**

## Local verification (2026-12-10, Python 3.12.3)
- 208 spec-format cases (fixed edge cases + 200 random, incl. duplicates, negatives, ±1e9): all match an O(n²) brute-force reference.
- N=5000 random case: correct, 0.032s runtime (limit 2s).
- Output verified in `/output/answer.txt`.

## Status
Prepared and locally verified. Awaiting 李志杰 confirmation to submit. Because ties break toward earlier submissions, submitting early matters more than squeezing a few more bytes.
