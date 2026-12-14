class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        buckets = defaultdict(list)

        for string in strs:
            sortedVer = "".join(sorted(string))
            buckets[sortedVer].append(string)

        for key in buckets:
            result.append(buckets[key])

        return result

        
