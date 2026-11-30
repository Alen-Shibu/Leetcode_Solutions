class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        freq_count = [0] * 26

        for char in s:
            freq_count[ord(char) - ord('a')] += 1

        for char in t:
            freq_count[ord(char) - ord('a')] -= 1

        for count in freq_count:
            if count!=0:
                return False
        
        return True
