class Solution:
    def roman_to_int(self, s: str) -> int:
        match s:
            case 'I': return 1
            case 'V': return 5
            case 'X': return 10
            case 'L': return 50
            case 'C': return 100
            case 'D': return 500
            case 'M': return 1000
            case _: return 0

    def roman_pair_value(self, s: str) -> int:
        first_char = s[0]
        second_char = s[1]
        return self.roman_to_int(second_char) - self.roman_to_int(first_char)

    def is_valid_roman_pair(self, s: str) -> bool:
        first_char = s[0]
        if (len(s) == 1):
            second_char = '-'
        else:
            second_char = s[1]

        if first_char == 'I' and second_char in ['V', 'X']:
            return True
        elif first_char == 'X' and second_char in ['L', 'C']:
            return True
        elif first_char == 'C' and second_char in ['D', 'M']:
            return True
        return False

roman = "MCMXCIV"
pair = ''
p = 0
int_value = 0
while p < len(roman):
    pair = roman[p:p+2]
    if Solution().is_valid_roman_pair(pair):
        int_value += Solution().roman_pair_value(pair)
        p += 1 #step one to avoid invalid pairs
    else:
        int_value += Solution().roman_to_int(pair[0])
    p += 1

print(int_value)