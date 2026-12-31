class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge_sort(arr):
            if len(arr)<=1:
                return arr
            mid=len(arr)//2
            left=merge_sort(arr[:mid])
            right=merge_sort(arr[mid:])
            return merge(left,right)
        def merge(left,right):
            result=[]
            i,j=0,0
            l=len(left)
            r=len(right)
            while i<l and j<r:
                if left[i]<=right[j]:
                    result.append(left[i])
                    i+=1
                else:
                    result.append(right[j])
                    j+=1
            while i<l:
                result.append(left[i])
                i+=1
            while j<r:
                result.append(right[j])
                j+=1
            return result
        return merge_sort(nums)
        