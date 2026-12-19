class Solution:
    def compress(self, chars: List[str]) -> int:
        left = 0 #start of curr char group
        right = 0 #end of current char group
        write = 0 # next avalible position 

        while left < len(chars):
            # 1. Find the end of the consecutive character group
            while right < len(chars) and chars[left] == chars[right]:
                right += 1

            # 2. Calculate the number of consecutive occurrences
            count = right - left

            # 3. Write the group's character into the original array
            chars[write] = chars[left]
            write += 1

            # 4. If the character repeats, write each digit of its count
            # For example, 12 is written as "1" followed by "2"
            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1
            # 5. Move left to the beginning of the next group
            left = right

        # 6. Return the total number of compressed characters
        return write