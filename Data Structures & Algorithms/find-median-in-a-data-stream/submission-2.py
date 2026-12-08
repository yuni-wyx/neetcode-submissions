import statistics
class MedianFinder:

    def __init__(self):
        self.arr = []

    def addNum(self, num: int) -> None:

        self.arr.append(num)
        self.arr.sort()

    def findMedian(self) -> float:

        arr = self.arr
        n = len(arr)

        if n % 2 == 0:
            median =  (arr[n//2 - 1] + arr[n//2]) / 2
        else:
            median = arr[n//2]

        
        return median

        
        