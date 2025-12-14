# https://leetcode.com/problems/two-sum/description/?envType=problem-list-v2&envId=array
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """Return indices of the two numbers that add up to target.

        Uses a single-pass hashmap for O(n) time and O(n) space.
        """
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        # According to the problem statement, there is exactly one solution,
        # so this line should never be reached in valid inputs.
        raise ValueError("No two sum solution")


if __name__ == "__main__":
    # Quick manual test
    example_nums = [2, 7, 11, 15]
    example_target = 9
    result = Solution().twoSum(example_nums, example_target)
    print(result)