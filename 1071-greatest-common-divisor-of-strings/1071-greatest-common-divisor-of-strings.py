
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        ans = ""

        for i in range(len(str1)):
            sub = str1[:i+1]

            if len(str1) % len(sub) == 0 and len(str2) % len(sub) == 0:
                if sub * (len(str1) // len(sub)) == str1:
                    if sub * (len(str2) // len(sub)) == str2:
                        ans = sub

        return ans
