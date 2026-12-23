class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        total = 0
        res=[]
        for i in range(len(nums)):
            if nums[i]>0:
                break
            if i>0 and nums[i] == nums[i-1]:
                continue
            l,r = i+1,len(nums)-1
            
            
            while l<r:

                current= nums[i]+nums[l]+nums[r]
                if current == total:
                    res.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                    while l<r and nums[l] == nums[l-1]:
                        l+=1
                elif current < total:
                    l+=1
                elif current >total:
                    r-=1
        return res
                    

        