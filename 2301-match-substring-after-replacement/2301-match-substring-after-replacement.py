class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        # 128x128 ASCII lookup table for O(1) character compatibility check
        can_replace = [[False] * 128 for _ in range(128)]
        for c in range(128):
            can_replace[c][c] = True

        for old_ch, new_ch in mappings:
            can_replace[ord(old_ch)][ord(new_ch)] = True

        s_codes = [ord(ch) for ch in s]
        sub_codes = [ord(ch) for ch in sub]

        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                if not can_replace[sub_codes[j]][s_codes[i + j]]:
                    matched = False
                    break
            if matched:
                return True

        return False