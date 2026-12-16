class Solution:
    def isValid(self, s: str) -> bool:
        sta = []
        for i in range(len(s)):
            if s[i] == "(" or s[i] == "{" or s[i] == "[":
                sta.append(s[i])
            elif len(sta) == 0:
                return False
            else:
                if s[i] == ")" and sta.pop() != "(":
                    return False
                elif s[i] == "}" and sta.pop() != "{":
                    return False
                elif s[i] == "]" and sta.pop() != "[":
                    return False
        return len(sta) == 0