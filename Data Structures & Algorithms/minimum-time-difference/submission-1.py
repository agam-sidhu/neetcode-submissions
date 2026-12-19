class Solution:
    def findMinDifference(self, timePoints: List[str]) -> int:
        minutes = []

        for time in timePoints:
            hour, minute = map(int, time.split(":"))
            convert = hour * 60 + minute
            minutes.append(convert)
        minutes.sort()
        min_distance = 1440
        time_low = minutes[0]
        for time in minutes[1:]:
            distance = time - time_low
            if distance == 0:
                return 0
            min_distance = min(distance, min_distance)
            time_low = time
        min_distance = min(min_distance, 1440-minutes[-1]+minutes[0])
        return min_distance


        


        
