class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_ones = 0
        temp = 0
        
        #[1,1,1,0,0,1,1,0,1,1,1,0]
        for num in nums:
            if num == 1:
                temp += 1

            elif num == 0:
                if max_ones <= temp:
                    max_ones = temp
                    temp = 0
                else:
                    temp = 0
                    continue
            
        if max_ones <= temp:
            max_ones = temp

        return max_ones