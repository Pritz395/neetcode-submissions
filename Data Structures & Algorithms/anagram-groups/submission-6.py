class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        charmap=defaultdict(list)

        for s in strs:
            pos=''.join(sorted(s))
            charmap[pos].append(s)
        return list(charmap.values())