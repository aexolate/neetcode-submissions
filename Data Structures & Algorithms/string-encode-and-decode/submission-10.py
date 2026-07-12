class Solution:
    DELIMITER = '#'

    def encode(self, strs: List[str]) -> str:
        encoded_str = ''

        for s in strs:
            length = len(s)
            encoded_str += f'{length}{self.DELIMITER}{s}'
        
        return encoded_str


    def decode(self, s: str) -> List[str]:
        print(s)
        res = []
        start_idx = 0
        i = 0
        while i < len(s):
            if s[i] == self.DELIMITER:
                length = s[start_idx:i]

                word_start_idx = i + 1
                # non-inclusive of last character
                word_end_idx = i + 1 + int(length)  

                word = s[word_start_idx: word_end_idx]
                res.append(word)
                start_idx = word_end_idx
                i = start_idx
            i += 1

        return res

