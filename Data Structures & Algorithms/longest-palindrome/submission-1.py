class Solution:
    def longestPalindrome(self, s: str) -> int:
        freq = defaultdict(int)
        for char in s:
            freq[char] += 1
        has_odd = False
        total = 0
        for key, value in freq.items():
            if value % 2 != 0:
                has_odd = True
                total += value - 1
            else:
                total += value

        if has_odd:
            total += 1
        return total 
        
        