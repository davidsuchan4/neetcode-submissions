class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        nodes = {}
        graph = defaultdict(list)
        nodes = dict.fromkeys(range(1, n + 1), float("inf"))
        for time in times:
            graph[time[0]].append((time[1], time[2]))
        nodes[k] = 0
        heap = []
        heapq.heappush(heap, (0, k))
        processed = set()
        while heap:
            dist, cur = heapq.heappop(heap)

            if cur in processed:
                continue
            
            for edge in graph[cur]:
                if edge[1] + dist < nodes[edge[0]]:
                    nodes[edge[0]] = edge[1] + dist
                    heapq.heappush(heap, (nodes[edge[0]], edge[0]))
            processed.add(cur)
        ans = max(nodes.values())
        return ans if ans < float("inf") else -1




        