class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        l=max(nums)
        r=sum(nums)
        res=r
        def cansplit(largest):
            cursum=0
            subarray=0
            for n in nums:
                cursum+=n
                if cursum>largest:
                    subarray+=1
                    cursum=n
            return subarray+1<=k
        while l<=r:
            mid=(l+r)//2
            if cansplit(mid):
                res=mid
                r=mid-1
            else:
                l=mid+1
        return res

