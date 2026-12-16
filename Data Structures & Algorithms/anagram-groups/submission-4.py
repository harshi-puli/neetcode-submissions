class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            order = "".join(sorted(list(s)))

            res[order].append(s)
        
        return [res[key] for key in res.keys()]