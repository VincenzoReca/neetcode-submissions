class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        w1 = w2 = 0
        length1 = len(word1)
        length2 = len(word2)
        max_len = max(length1, length2)
        res = []

        for i in range(max_len):
            if i < length1:
                res.append(word1[i])
            if i < length2:
                res.append(word2[i])

        return ''.join(res)