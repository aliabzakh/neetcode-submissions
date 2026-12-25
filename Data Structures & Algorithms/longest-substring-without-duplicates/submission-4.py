class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = len(s)
        longest_substring = set()
        longest_count = 0
        count = 0

        for i in range(length):
            if(s[i] not in longest_substring):
                longest_substring.add(s[i])
                count += 1
            else:
                if(count > longest_count):
                    longest_count = count
                
                count = 0

                longest_substring.clear()
                
        return longest_count



        