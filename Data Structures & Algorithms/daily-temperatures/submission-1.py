class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stackN, stackInd = [],[]
        res = [0] * len(temperatures)

        for i,n in enumerate(temperatures):
            while stackN and n > stackN[-1]:
                idx = stackInd.pop()
                stackN.pop()

                res[idx] = i - idx
            
            stackN.append(n)
            stackInd.append(i)

        return res