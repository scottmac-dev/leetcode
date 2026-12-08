## Leetcode solutions

A repo for practicing and learning data structures and algorithms via direct
leetcode questions and general exploration

Top level folders are explicit leetcode solutions primarily in python and rust.
Generally shows progression from brute force solution to something reasonably
efficient.

algos/ folder are not leetcode specific but just try to implement specific
algorithms in a leetcode style fashion, probably in a language unsupported on
leetcode like zig or omcaml.

assembly/ folder is for learning x86 assembly basics

data-structures/ folder are not leetcode specific but aim to implement various
data structures useful in software engineering

dynamic-programming/ folder specifically for dp practice and related leetcode
questions

### Notes 

Strategies for identifying the problem and solution pattern

Based on problem:
- mix/max/count choices = DP or greedy algo 
- all combos/permutations = backtracking or recursion 
- find pattern/find path = BFS 
- top-k/k-th largest = heap 
- contiguous subarr/substr = sliding window 
- subsequence not contiguous = DP

Based on input type:
- two arrays/strings = 2D DP 
- sorted data = binary search or double pointer movements 
- grid / relationships = graph traversal 

Based on Big-O expectations 
- O(2^n) = backtracking, bitmasking 
- O(n^2) = 2D DP, nested loops 
- O(n log n) or O(n) = sort, heap, sliding window, hashing
- O(log n) = binary search

Strategies for solving incrementally
- Identify brute force solution that succeeds even if bad efficiency
- Identify recomputation points 
    - same subproblems repeated = memo or DP
    - rescanning same range = sliding window 
    - searching a value repeated = hash map 
    - repeated find min/max = heap
