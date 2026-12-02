from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(x: int, y: int) -> None:
            rx, ry = find(x), find(y)
            if rx == ry:
                return
            if rank[rx] < rank[ry]:
                parent[rx] = ry
            elif rank[rx] > rank[ry]:
                parent[ry] = rx
            else:
                parent[ry] = rx
                rank[rx] += 1

        for a, b in pairs:
            union(a, b)

        comp_indices = defaultdict(list)
        comp_chars = defaultdict(list)

        for i, ch in enumerate(s):
            root = find(i)
            comp_indices[root].append(i)
            comp_chars[root].append(ch)

        res = list(s)
        for root in comp_indices:
            comp_chars[root].sort()
            for idx, ch in zip(comp_indices[root], comp_chars[root]):
                res[idx] = ch

        return "".join(res)