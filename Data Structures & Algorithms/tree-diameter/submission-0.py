    
class Solution:
    from collections import defaultdict

    def treeDiameter(self, edges):
        if not edges:
            return 0

        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        diameter = 0

        def dfs(node, parent):
            nonlocal diameter
            top1 = top2 = 0  # Longest and second-longest paths going down from node

            for nei in graph[node]:
                if nei == parent:
                    continue

                # 1. Recurse into child first (bottom-up)
                depth = 1 + dfs(nei, node)

                # 2. Keep the two deepest child paths
                if depth > top1:
                    top1, top2 = depth, top1
                elif depth > top2:
                    top2 = depth

            # Longest path bending through this node
            diameter = max(diameter, top1 + top2)

            # 3. Return the single deepest path up to the parent
            return top1

        dfs(0, -1)
        return diameter
        
        
        