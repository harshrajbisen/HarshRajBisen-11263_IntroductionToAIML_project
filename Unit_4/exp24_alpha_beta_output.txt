ALPHA-BETA PRUNING vs MIN-MAX
==============================================================================
Tree A (depth 2: MAX root, three MIN nodes)
  tree = [[3, 12, 8], [2, 4, 6], [14, 5, 2]]
  Min-Max    : value = 3, nodes visited = 13
  Alpha-Beta : value = 3, nodes visited = 11  (saved 2 nodes, 15.4% fewer)
      PRUNE at root.1: alpha=3, beta=2 -> skipping 2 remaining child(ren)
  Same answer from both: True
------------------------------------------------------------------------------
Tree B (depth 3: MAX, MIN, MAX, leaves)
  tree = [[[5, 6], [7, 4, 5]], [[3]], [[6], [6, 9]], [[7], [5], [9, 8]]]
  Min-Max    : value = 6, nodes visited = 26
  Alpha-Beta : value = 6, nodes visited = 18  (saved 8 nodes, 30.8% fewer)
        PRUNE at root.0.1: alpha=7, beta=6 -> skipping 2 remaining child(ren)
      PRUNE at root.2: alpha=6, beta=6 -> skipping 1 remaining child(ren)
      PRUNE at root.3: alpha=6, beta=5 -> skipping 1 remaining child(ren)
  Same answer from both: True
------------------------------------------------------------------------------
Tree C (depth 4, 16 leaves)
  tree = [[[[3, 5], [6, 9]], [[1, 2], [0, -1]]], [[[7, 4], [2, 3]], [[8, 1], [5, 6]]]]
  Min-Max    : value = 4, nodes visited = 31
  Alpha-Beta : value = 4, nodes visited = 29  (saved 2 nodes, 6.5% fewer)
          PRUNE at root.0.1.1: alpha=1, beta=0 -> skipping 1 remaining child(ren)
          PRUNE at root.1.0.1: alpha=4, beta=2 -> skipping 1 remaining child(ren)
  Same answer from both: True
------------------------------------------------------------------------------
Tic-Tac-Toe, X to move (value of the position with perfect play):
  empty board                          value Min-Max = +0, Alpha-Beta = +0 | nodes 549,946 vs 18,297 (96.7% fewer)
  X in corner (square 1), O to move    value Min-Max = +0, Alpha-Beta = +0 | nodes  59,705 vs  2,338 (96.1% fewer)
  X: 1,5  O: 2  (X to move)            value Min-Max = +1, Alpha-Beta = +1 | nodes   1,061 vs    270 (74.6% fewer)
