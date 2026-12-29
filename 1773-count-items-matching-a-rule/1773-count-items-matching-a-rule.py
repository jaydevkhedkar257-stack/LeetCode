class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        ctr = 0
        for i_type, color, name in items:
            if ruleKey == "type" and ruleValue == i_type:
                ctr += 1
            elif ruleKey == "color" and ruleValue == color:
                ctr += 1
            elif ruleKey == "name" and ruleValue == name:
                ctr += 1
        return ctr
