class Solution:
    def reverseWords(self, s: str) -> str:
        words=s.split()
        ans=[]

        for i in range(len(words)-1,-1,-1):
            ans.append(words[i])

        result = " ".join(ans)

        return result