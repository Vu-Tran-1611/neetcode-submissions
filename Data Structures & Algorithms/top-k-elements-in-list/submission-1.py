class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = defaultdict(int) 
        for i in nums: 
            hmap[i]+=1 

        listKeys = []
        for key,v in hmap.items(): 
            listKeys.append((v,key)) 

        listKeys = sorted(listKeys,reverse=True)
        out = []
        for i in range(0,k): 
            out.append(listKeys[i][1]) 

        return out