class Solution:
    def partition(self, s: str) -> List[List[str]]: 
        res = [] 
        path = []
        def palindrome(string): 
            return string == string[::-1]
        
        def backtrack(start): 
            if start == len(s): 
                res.append(path.copy()) 
                return 
            
            for i in range(start, len(s)): 
                string = s[start:i+1] 
                if palindrome(string): 
                    path.append(string) 
                    backtrack(i+1) 
                    path.pop() 
        backtrack(0) 
        return res 