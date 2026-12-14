class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        countS, countT = {}, {}

        for i in range(len(s)): 
                                 #iterates through the string s & instantiate it to the hashmap countS
            
            countS[s[i]] =  1 + countS.get(s[i],0) #Since the key doesn't already exist, it saves a placeholde r value of 0
            countT[t[i]] =  1 + countT.get(t[i],0)

        for c in countS:
            if countS[c] != countT.get(c,0):
                return False
        return True