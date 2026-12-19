class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0: return False 
        mp = defaultdict(int) 
        for n in hand: mp[n] += 1 

        hand.sort()

        for n in hand: 
            if mp[n]: 
                for j in range(n,n + groupSize):  
                    if not mp[j]: return False 
                    mp[j] -= 1  
 
        return True 