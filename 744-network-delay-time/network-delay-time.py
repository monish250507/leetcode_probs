class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = [[] for _ in range(n+1)]
        for u , v , w in times:
            graph[u].append((v,w))
        dist= [float("inf")]*(n+1)
        dist[k]=0
        pq = [(0,k)]
        while pq:
            t, u = heapq.heappop(pq)
            if t > dist[u]: continue 
            for v , w in graph[u]:
                if t+w < dist[v]:
                    dist[v]=t+w
                    heapq.heappush(pq,(dist[v],v))
        ans = max(dist[1:])
        return ans if ans<float("inf") else -1