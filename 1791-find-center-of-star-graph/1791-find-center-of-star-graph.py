class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        u, v = edges[0]
        if u == edges[1][0] or u == edges[1][1]:
            return u
        return v
        