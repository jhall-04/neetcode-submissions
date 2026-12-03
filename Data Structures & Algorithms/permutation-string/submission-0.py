class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        s1_ct = len(s1)
        s1_letters = {}
        for c in s1:
            s1_letters[c] = s1_letters.get(c, 0) + 1
        l, r = 0, 0
        while r < len(s2):
            # Check if window needs to shrink
            while r - l + 1 > len(s1):
                if s2[l] in s1_letters:
                    s1_letters[s2[l]] += 1
                    if s1_letters[s2[l]] > 0:
                        s1_ct += 1
                l += 1
            # Check if r is in s1
            if s2[r] in s1_letters:
                s1_letters[s2[r]] -= 1
                if s1_letters[s2[r]] >= 0:
                    s1_ct -= 1
            r += 1
            if s1_ct == 0:
                return True

        
            
        return False
        
        