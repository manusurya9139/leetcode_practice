#https://leetcode.com/problems/median-of-two-sorted-arrays/description/?envType=problem-list-v2&envId=arrayfrom typing import List
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        """Find the median of two sorted arrays.

        Merges the two arrays and finds the median in O(m + n) time and O(m + n) space.
        """
        merged = []
        i, j = 0, 0
        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                merged.append(nums1[i])
                i += 1
            else:
                merged.append(nums2[j])
                j += 1
        # Append remaining elements
        merged.extend(nums1[i:])
        merged.extend(nums2[j:])
        
        n = len(merged)
        if n % 2 == 1:
            return float(merged[n // 2])
        else:
            return (merged[n // 2 - 1] + merged[n // 2]) / 2.0