class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = []
        n = len(s)
        
        for i in range(n):
            if i % 2 == 0:
                ans.append(s[i])
            else:
                shift = int(s[i])
                prev = s[i - 1]
                new = chr(ord(s[i - 1]) + shift)
                ans.append(new)
            
        return "".join(ans)