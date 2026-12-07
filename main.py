class Solution:
    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:
        adj_list = [[] for _ in range(n)]
        for u,v in connections:
            adj_list[u].append(v)
            adj_list[v].append(u)
        time = 0
        dfn = [-1] * n
        low = [0] * n
        res = []
        def dfs(u,parent):
            nonlocal time
            time += 1
            dfn[u] = low[u] = time
            for v in adj_list[u]:
                if v == parent:
                    continue
                if dfn[v] == -1:
                    dfs(v,u)
                    low[u] = min(low[u], low[v])
                    if low[v] > dfn[u]:
                        res.append((u, v))
                else:
                    low[u] = min(low[u],dfn[v])
        for i in range(n):
            if dfn[i] == -1:
                dfs(i, -1)
        return res