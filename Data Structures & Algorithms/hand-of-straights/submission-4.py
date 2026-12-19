class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool: 
        if len(hand) % groupSize != 0: return False 

        mp = defaultdict(int) 
        for n in hand: 
            mp[n] += 1 
        
        hand.sort()
        
        for n in hand: 
            if mp[n]: 
                for i in range(n,groupSize + n): 
                    if not mp[i]: return False 
                    mp[i] -= 1 
        
        return True 

       
