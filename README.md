# 32 Road Networks — Fastest Python Shortest Paths

[![make.fun bounty](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/hioraeriska/road-networks-v7/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/hioraeriska/road-networks-v7/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Multi-source Dijkstra in pure Python, tuned for least CPU time.

- Integers are parsed with the C JSON scanner after whitespace bytes are
  translated to commas, so the `json` package is never imported.
- Roads are stored interleaved as target, weight pairs per node.
- Heap entries pack distance and node into one integer via `_heapq`.
- Maps whose road lengths are all small settle through a circular Dial
  bucket queue instead of a heap.

The program reads `/input/<id>.in` and writes `/output/<id>.out`, one
line per map: reachable node count and the sum of shortest distances
from the nearest hub. With no test file in `/input` it reads stdin and
writes stdout instead, for the public sample.
