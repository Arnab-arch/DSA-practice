class NumArray(object):

    def __init__(self, nums):
        self.prefix  = [0]*(len(nums)+1) 

        for i in range (len(nums)):
            self.prefix[i+1] = self.prefix[i]+nums[i]        

    def sumRange(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: int
        """
        sum = self.prefix[right+1]- self.prefix[left]
        return sum 




# Brute Force 
# take left and right , initialize a variable total = 0 , move from left to right and add all the elements in total 

# issue with Brute force would be that for every query the time it takes is O(n) imagine you have 5000 queries 
# then it would take 50000 * O(n)   =====> alot of time 
# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)