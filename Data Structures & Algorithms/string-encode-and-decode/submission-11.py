class Solution:

    # format
    # <len>,<str> ... <len>,<str>

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += (f'{len(s)},{s}')
        return res


    def decode(self, s: str) -> List[str]:
        num = ""
        n_left = -1
        t_str = ""
        res = []
        READING_MODE = False
        for c in s:
            if READING_MODE:
                t_str += c
                n_left -= 1

                if n_left == 0:
                    res.append(t_str)
                    READING_MODE = False
                continue

            if c != ',':
                num += c
            else:
                n_left = int(num)
                num = ""
                t_str = ""
                if n_left == 0:
                    res.append("")
                else:
                    READING_MODE = True

        return res
