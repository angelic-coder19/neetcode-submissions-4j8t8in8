"""
input: array of positions, array of speeds of each car, int target
output: the number of different car fleets arriving at destination

position = [4,1,0,7],  target = 10 
           [2,2,1,1]
           [3,4.5,10,3]
ps_s = {7:1,4:2,1:2,0:1}
                     ^
times = [3,4.5,10] < strictly increasing

- Times list, stictly increasing
- create a dictionary mapping each postiong to its spead 
- Sort the dictionary by key (position)
- Go through the dictionary position and speed paris in sorted 
    - calculate time (target - position) / speed
    - If this time is greater than the last time on stack:
        - add this time to stack/times
- return lenth of times

"""
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        times = []
        pos_speed = {position[i]: speed[i] for i in range(len(position))}
        position = sorted(position, reverse=True)
        for pos in position:
            time = (target - pos) / pos_speed[pos]

            if times and time <= times[-1]:
                continue

            times.append(time)
        
        return len(times)