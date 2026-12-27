class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        curr_t = 0
        if x < 70:
            if curr_t + fastRate > t:
                return x
        elif x >= 70:
            if curr_t + slowRate > t:
                return x

        while curr_t < t and x < 100:
            if x < 70:
                x += 1
                curr_t += fastRate
                next_rate = fastRate if x < 70 else slowRate
                if curr_t + next_rate > t:
                    break
            elif x >= 70:
                x += 1
                curr_t += slowRate
                if curr_t + slowRate > t:
                    break

        if x > 100:
            return 100
        return x