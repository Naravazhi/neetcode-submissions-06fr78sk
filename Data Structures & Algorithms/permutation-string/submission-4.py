class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # fixed window length of s1 ---> have a char map for s1 and a running char map for s2 
        if len(s1) > len(s2):
            return False

        s1_charmap = {}
        running_charmap = {}

        for i in range(len(s1)):
            s1_charmap[s1[i]] = 1 + s1_charmap.get(s1[i], 0)
            running_charmap[s2[i]] = 1 + running_charmap.get(s2[i], 0)

        if s1_charmap == running_charmap:
            return True

        for i in range(len(s1), len(s2)):
            running_charmap[s2[i]] = 1 + running_charmap.get(s2[i], 0)

            left = i - len(s1)
            running_charmap[s2[left]] -= 1

            if running_charmap[s2[left]] == 0:
                del running_charmap[s2[left]]

            if s1_charmap == running_charmap:
                return True
        return False








