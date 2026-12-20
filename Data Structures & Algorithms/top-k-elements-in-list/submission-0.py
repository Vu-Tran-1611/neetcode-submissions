class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = defaultdict(int) 
        for i in nums: 
            hmap[i]+=1 

        listKeys = list(hmap.keys()) 
        listKeys = sorted(listKeys,reverse=True) 

        return listKeys[:k]