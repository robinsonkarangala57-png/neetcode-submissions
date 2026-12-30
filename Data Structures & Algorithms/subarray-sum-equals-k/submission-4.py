class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum=[0]
        for num in nums:
            prefix_sum.append(prefix_sum[-1]+num)
        hashma={}
        result=0
        for element in prefix_sum:
            if element-k in hashma:
                result+=hashma[element-k]
                hashma[element]=hashma.get(element,0)+1
            else:
                hashma[element]=hashma.get(element,0)+1
        return result