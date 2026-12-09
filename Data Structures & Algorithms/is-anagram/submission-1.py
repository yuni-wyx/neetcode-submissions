class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        set_a = {}
        set_b = {}

        for i in s:
            set_a[i] = set_a.get(i, 0) + 1
        
        for j in t:
            set_b[j] = set_b.get(j, 0) + 1

        if set_a == set_b:
            return True
        
        return False