from collections import deque, defaultdict

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # Assign a unique group ID to each ungrouped (-1) item
        total_groups = m
        for i in range(n):
            if group[i] == -1:
                group[i] = total_groups
                total_groups += 1

        item_adj = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_adj = [[] for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_grp = group[curr]
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                prev_grp = group[prev]
                if prev_grp != curr_grp:
                    group_adj[prev_grp].append(curr_grp)
                    group_indegree[curr_grp] += 1

        def topo_sort(adj: list[list[int]], indegree: list[int]) -> list[int]:
            queue = deque(node for node, deg in enumerate(indegree) if deg == 0)
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in adj[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == len(indegree) else []

        group_order = topo_sort(group_adj, group_indegree)
        if not group_order:
            return []

        item_order = topo_sort(item_adj, item_indegree)
        if not item_order:
            return []

        # Group sorted items while preserving their valid relative order
        grouped_items = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        res = []
        for grp in group_order:
            res.extend(grouped_items[grp])

        return res