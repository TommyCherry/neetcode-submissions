class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        cars = sorted(zip(position, speed), reverse = True)
        
        curr = 0
        ans = 0

        for pos, spd in cars:
            time = (target - pos) / spd
            if time > curr:
                ans += 1
                curr = time
        return ans
