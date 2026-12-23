class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = {}
        current_appeal = 0
        total_appeal = 0
        
        for i, ch in enumerate(s):
            prev_index = last_seen.get(ch, -1)
            current_appeal += i - prev_index
            total_appeal += current_appeal
            last_seen[ch] = i
            
        return total_appeal