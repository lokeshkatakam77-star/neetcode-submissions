class Solution:
    def isPalindrome(self, s: str) -> bool:
        s.replace(" ","")
        ans1 = ""
        ans2 = ""
        for char in s:
            if(char.isalnum()):
                ans1+=char.lower()

        for ch in reversed(s):
            if(ch.isalnum()):
                ans2+=ch.lower()
        return ans1==ans2

