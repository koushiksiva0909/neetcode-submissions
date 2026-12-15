class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        num=[]
        for i in nums1:
            if i in nums2:
                if i in num:
                    continue
                num.append(i)
        return num

        