class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        indegrees = [0] * (n + 1)

        adj = [[] for _ in range(n+1)]

        for ai, bi in trust:
            indegrees[bi] += 1
            adj[ai].append(bi)
        
        q = deque()
        for i in range(1, n+1):
            if indegrees[i] == n - 1 and len(adj[i]) == 0:
                return i
        
        return -1 

