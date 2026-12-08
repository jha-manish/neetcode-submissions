class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groupAnagram = {}

        for s in strs:
            count = [0] * 26

            for a in s:
                count[ord(a) - ord('a')] += 1

            key = tuple(count)

            if key not in groupAnagram:
                groupAnagram[key] = []

            groupAnagram[key].append(s)

        return list(groupAnagram.values())