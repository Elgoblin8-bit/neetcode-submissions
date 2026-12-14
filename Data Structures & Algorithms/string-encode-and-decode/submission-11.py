class Solution:

    def encode(self, strs: List[str]) -> str:
        # ["Hello","World"]
        if not strs:
            return ""
        result = "|,,".join(strs)
        result += "|,,"
        # "Hello|,,World|,,"
        return result

    def decode(self, s: str) -> List[str]:
        # "Hello|,,World|,,"
        if s == "":
            return []

        result = []
        entry = ""
        delimiter = "|,,"
        limiterCheck = ""
        
        for character in s:
            limiterCheck += character
            if delimiter in limiterCheck:
                entry = entry[:-2]
                result.append(entry)
                entry = ""
                limiterCheck = ""
                continue
            entry += character
        return result

