
class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        vowels = 'aeiou'
        count = 0

        # Count vowels in the first window
        for i in range(k):
            if s[i] in vowels:
                count += 1

        max_vow = count

        # Slide the window
        for i in range(k, len(s)):

            # Remove the character leaving the window
            if s[i-k] in vowels:
                count -= 1

            # Add the new character entering the window
            if s[i] in vowels:
                count += 1

            max_vow = max(max_vow, count)

            # Optimization: maximum possible answer reached
            if max_vow == k:
                return k

        return max_vow
