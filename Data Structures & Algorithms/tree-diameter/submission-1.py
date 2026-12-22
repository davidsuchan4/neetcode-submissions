class Solution:
    def treeDiameter(self, edges: List[List[int]]) -> int:
        tree = defaultdict(list)
        for start, end in edges:
            tree[start].append(end)
            tree[end].append(start)
        
        ret = 0
        def dfs(curr, parent):
            nonlocal ret
            m1 = m2 = 0
            for nei in tree[curr]:
                if nei == parent:
                    continue
                depth = 1 + dfs(nei, curr)
                if depth > m1:
                    m1, m2 = depth, m1
                elif depth > m2:
                    m2 = depth
            
            ret = max(ret, m1 + m2)
            return m1
        
        dfs(0, -1)
        return ret