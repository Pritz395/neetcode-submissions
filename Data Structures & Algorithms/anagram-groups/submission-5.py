class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result=defaultdict(list)

        for s in strs:
            anagram=''.join(sorted(s))
            result[anagram].append(s)

        return list(result.values())