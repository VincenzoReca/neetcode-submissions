class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        seen = set()
        trustee = {}
        
        for person in trust:
            seen.add(person[0])
            trustee[person[1]] = trustee.get(person[1], 0) + 1
        
        for person in range(1, n+1):
            if person not in seen and trustee.get(person, 0) == n-1:
                return person
        return -1
        