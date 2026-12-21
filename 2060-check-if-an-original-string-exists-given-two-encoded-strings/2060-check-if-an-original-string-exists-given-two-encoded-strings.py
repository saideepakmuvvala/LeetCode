class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)
        from functools import lru_cache

        @lru_cache(None)
        def dfs(i, j, diff):

            # Both strings are processed
            if i == n and j == m:
                return diff == 0

            # CASE 1: Read digits from s1
            if i < n and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True

            # CASE 2: Read digits from s2
            if j < m and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True

            # CASE 3: s1 has extra unknown characters
            if diff > 0:
                if j < m and s2[j].isalpha():
                    return dfs(i, j + 1, diff - 1)

            # CASE 4: s2 has extra unknown characters
            elif diff < 0:
                if i < n and s1[i].isalpha():
                    return dfs(i + 1, j, diff + 1)

            # CASE 5: Both have letters
            else:
                if i < n and j < m:
                    if s1[i].isalpha() and s2[j].isalpha():

                        if s1[i] == s2[j]:
                            return dfs(i + 1, j + 1, 0)

            return False
        return dfs(0, 0, 0)
