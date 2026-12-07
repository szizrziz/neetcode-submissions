class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        cursum=0
        res=0
        cnt={0:1} #prefixsum->freq of this prefix sum
        for n in nums:
            cursum+=n
            diff=cursum-k
            res+=cnt.get(diff,0)
            cnt[cursum]=1+cnt.get(cursum,0)
        return res
        