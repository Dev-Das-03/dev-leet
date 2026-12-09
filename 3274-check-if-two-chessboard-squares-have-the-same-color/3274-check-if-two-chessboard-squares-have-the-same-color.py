class Solution:
    def checkTwoChessboards(self, coordinate1: str, coordinate2: str) -> bool:
        if ((ord(coordinate1[0])+int(coordinate1[1]))%2==0 and (ord(coordinate2[0])+int(coordinate2[1]))%2==0) or ((ord(coordinate1[0])+int(coordinate1[1]))%2!=0 and (ord(coordinate2[0])+int(coordinate2[1]))%2!=0):
            return True
        else:
            return False