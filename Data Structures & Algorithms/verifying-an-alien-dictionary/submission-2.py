class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        alp = {}

        for index, letter in enumerate(order):
            alp[letter] = index
        
        for i in range(len(words)-1):
            w1 = words[i]
            w2 = words[i+1]
            l1 = len(w1)
            l2 = len(w2)
            diff_found = False

            for j in range(min(l1, l2)):
                if alp[w1[j]] > alp[w2[j]]:
                    return False
                elif alp[w1[j]] < alp[w2[j]]:
                    diff_found = True
                    break
                    
            if not diff_found and l1 > l2:
                return False
                
        return True