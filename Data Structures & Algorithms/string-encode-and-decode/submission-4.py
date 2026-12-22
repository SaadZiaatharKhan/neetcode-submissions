class Solution:

    def encode(self, strs: List[str]) -> str:
        # Approach for length_of_next_word# as delimiter.
        encoding = []
        for x in strs:
            encoding.append(f'{len(x)}#{x}')

        return "".join(encoding)


    def decode(self, s: str) -> List[str]:
        # Decode in the same way.
        original = []
        i = 0
        while i < len(s):
            length = 0
            # while the current character isn't #, parse the length of
            # the next string
            while s[i] != '#':
                length = (length * 10) + int(s[i])
                i += 1
            # Add extracted string to the list
            original.append(s[i+1:i+length+1])
            i+=length + 1
            
        return original
