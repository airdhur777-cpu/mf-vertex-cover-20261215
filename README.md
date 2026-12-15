# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/airdhur777-cpu/mf-vertex-cover-20261215/rank.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/airdhur777-cpu/mf-vertex-cover-20261215/reward.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Bounty: https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd
Listing: https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd

`main.py` reads a batch of up to 64 undirected graphs (N <= 40) from `/input/<id>.in` and writes each exact minimum vertex cover size to `/output/<id>.out`. It splits each graph into connected components, strips leaves (a leaf is always in some maximum independent set), then solves the remaining core as a maximum clique problem on the complement graph with a Tomita-style greedy colouring bound over bitmasks, seeded by a greedy independent-set lower bound. Duplicate edges collapse naturally in the adjacency bitmasks, and isolated vertices are ignored.
