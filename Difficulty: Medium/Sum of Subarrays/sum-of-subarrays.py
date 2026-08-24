class Solution:
    def subarraySum(self, arr):
        # code here
        n=len(arr)
        tot=0
        for i in range(n):
            tot+=arr[i]*(i+1)*(n-i)
        return tot