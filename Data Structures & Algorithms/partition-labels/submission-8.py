class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        mp = {}
        for i in range(len(s)): 
            mp[s[i]] = i 
        
        out = [] 
        farthest = 0 
        cnt = 0 
        for i in range(len(s)):  
            cnt += 1 
            farthest = max(farthest,mp[s[i]]) 
            if farthest == i: 
                out.append(cnt) 
                cnt = 0  

        return out 


        # x y x x y z b z b b  i  s  l 
        # 0 1 2 3 4 5 6 7 8 9  10 11 12 
        