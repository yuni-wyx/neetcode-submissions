class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for i in strs:
            length = len(i)
            encoded_string += str(length)
            encoded_string += '@'
            encoded_string += i
            # 5@Hello5@World

        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        word = ''

        left = 0
        right = 0

        while left < len(s):
            right = left
            while s[right] != '@':
                right += 1 
                # right = @, left = length第一個數字
            
            length = int(s[left:right])
            # length 可能會是兩位數

            start = right+1
            # 字的start會是@(right)下一個

            word = s[start: start+length]
            # word的長度

            decoded_strs.append(word)

            left = start+length
            # 新的word下一組

        return decoded_strs
