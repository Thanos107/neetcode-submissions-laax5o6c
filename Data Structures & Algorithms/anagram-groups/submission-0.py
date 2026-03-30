class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for i in strs:
            comp = ''.join(sorted(i))
            
            hashmap[comp].append(i)
            
        return list(hashmap.values()) 
            



        
        