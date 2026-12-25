class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        cars = sorted(zip(position, speed), reverse = True)
        
        curr = (target - cars[0][0]) / (cars[0][1])
        ans = 1

        for pos, spd in cars:
            time = (target - pos) / spd
            if time > curr:
                ans += 1
                curr = time
        return ans
