class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s)) != len(t):
            return False

        countS = {} #hashmap 1 
        # hashmap.keys(), hashmap.values(), hashmap.items()
        countT= {} # hashmap 2 -- append the count, key = letter, value = count
        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 +countT.get(t[i], 0)
        print(countS , countT)
        return countS == countT

        
     