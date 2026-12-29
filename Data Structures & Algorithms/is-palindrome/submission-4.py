class Solution:
    def isPalindrome(self, s: str) -> bool:
        sl=""
        s=s.lower()
        for i in s:
            if i in "abcdefghijklmnopqrstuvwxyz0123456789":
                sl+=i
        n=len(sl)
        print(sl)
        print(sl[:n//2],sl[n-1:n//2:-1])
        if n%2==0 and sl[:n//2]==sl[n-1:n//2-1:-1]:
            return True
        elif n%2!=0 and sl[:n//2]==sl[n-1:n//2:-1]:
            return True
        else:
            return False    