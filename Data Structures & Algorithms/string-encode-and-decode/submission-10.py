class Solution:

    def encode(self, strs: List[str]) -> str:
        s=""
        for i in strs:
            s+="@1Girish"+i
        
        return s
    def decode(self, s: str) -> List[str]:
        return [] if s=="" else s.split("@1Girish")[1:]