class Solution:
    def findAndReplacePattern(self, words: list[str], pattern: str) -> list[str]:
        def match(a, b):
            match_1 = {}
            match_2 = {}

            for ch_a, ch_b in zip(a, b):
                if ch_a in match_1 and match_1[ch_a] != ch_b:
                    return False
                
                if ch_b in match_2 and match_2[ch_b] != ch_a:
                    return False   
                
                match_1[ch_a] = ch_b
                match_2[ch_b] = ch_a

            return True
            
        ans = []

        for word in words:
            if match(word, pattern):
                ans.append(word)

        return ans