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
            
            length = int(s[left:right])

            start = right+1
            word = s[start: start+length]

            decoded_strs.append(word)

            left = start+length

        return decoded_strs
