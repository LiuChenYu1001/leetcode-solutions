class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")

        tem = []

        for ch in s:
            if ch in vowels:
                tem.append(ch)
        tem.sort()

        ans = []
        i = 0

        for ch in s:
            if ch in vowels:
                ans.append(tem[i])
                i += 1
            else:
                ans.append(ch)

        return "".join(ans)