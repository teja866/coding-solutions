class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        d={}
        for i in range(len(chars)):
            d[chars[i]]=limits[i]
        score=0

        for ch in word:
            if ch in d and d[ch]>0:
                score+=1
                d[ch]-=1
        return score