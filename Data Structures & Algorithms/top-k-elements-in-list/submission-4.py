class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        book={}
        for num in nums:
            book[num]=book.get(num,0)+1
        bucket=[[] for _ in range(len(nums)+1)]
        for element,freq in book.items():
            bucket[freq].append(element)
        result=[]
        for i in range(len(bucket)-1,-1,-1):
            for element in bucket[i]:
                result.append(element)
            if len(result)==k:
                return result
        