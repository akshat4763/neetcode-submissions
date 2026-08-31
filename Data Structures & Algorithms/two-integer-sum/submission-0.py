class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prev_map= {}

        for i in range(len(nums)):
            curr_num = nums[i]
            diff = target - curr_num
            if diff in prev_map:
                req_num = prev_map[diff]
                return [req_num,i]
            prev_map[curr_num] = i