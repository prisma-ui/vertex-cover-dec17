# Minimum Vertex Cover, Exactly and Fast

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/prisma-ui/vertex-cover-dec17/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/prisma-ui/vertex-cover-dec17/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover for batches of graphs up to 40 vertices: leaf and isolated-vertex reductions, component splitting, König's theorem via maximum matching on bipartite components, and Tomita MCQ branch-and-bound (maximum clique of the complement = maximum independent set) with greedy colouring bounds on the rest. Bitmask representation throughout, standard library only.

## Run

`python3 main.py` — reads the batch from `/input/<id>.in`, writes one cover size per graph to `/output/<id>.out`.
