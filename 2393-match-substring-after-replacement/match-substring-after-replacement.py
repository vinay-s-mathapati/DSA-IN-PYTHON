class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = {}

        for a, b in mappings:
            if a not in mp:
                mp[a] = set()
            mp[a].add(b)

        m = len(sub)

        for i in range(len(s) - m + 1):
            valid = True

            for j in range(m):
                if s[i+j] != sub[j] and s[i+j] not in mp.get(sub[j], set()):
                    valid = False
                    break

            if valid:
                return True

        return False