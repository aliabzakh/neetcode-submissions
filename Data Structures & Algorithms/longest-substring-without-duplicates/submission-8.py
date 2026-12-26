class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window_set = set()
        left = 0
        length = 0

        # Changing right to grow by one each time
        for right in range(len(s)):
            # If the array at index right is in the set...
            # Adding it would make a duplicate so shrink the window
            while s[right] in window_set:
                # Remove the one on the left
                window_set.remove(s[left])
                # Move left forward by one
                left += 1
            
            # Include the current element 
            window_set.add(nums[right])
            length = max(length, right - left + 1)

        return length
    
    