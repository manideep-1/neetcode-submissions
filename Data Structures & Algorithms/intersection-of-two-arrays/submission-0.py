class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        hm1={}
        for i in range(len(nums1)):
            hm1[nums1[i]]=1+hm1.get(nums1[i],0)
        hm2={}
        for i in range(len(nums2)):
            hm2[nums2[i]]=1+hm2.get(nums2[i],0)
            res=[]
        for i in hm1:
            if i in hm2:
                res.append(i)
        return res
        
        