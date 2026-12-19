class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0: 
            return False 

        hand.sort() 
        counter = defaultdict(int)
        for i,v in enumerate(hand): 
            counter[v] += 1 
        
        for n in hand: 
            if counter[n]: 
                for i in range(n,n + groupSize): 
                    if not counter[i]: return False 
                    counter[i] -= 1 
        
        return True 