class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        map = {}
        for word in strs:
            arr = [0] * 26
            for letter in word:
                arr[ord(letter) - ord('a')] += 1
            tup = tuple(arr)
            if tup in map:
                map[tup].append(word)
            else:
                map[tup] = [word]

        return list(map.values())