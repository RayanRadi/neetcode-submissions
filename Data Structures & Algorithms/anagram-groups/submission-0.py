class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        Hashmap = {}
        Output = []

        for i in strs:
            key = tuple(sorted(i)) ##alphabetical gimmick
            if key not in Hashmap:
                Hashmap[key] = []
            Hashmap[key].append(i)

        
        
        return list(Hashmap.values())