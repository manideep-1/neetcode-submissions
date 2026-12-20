class MedianFinder:

    def __init__(self):
        self.minH=[]
        self.maxH=[]

    def addNum(self, num: int) -> None:
        if self.minH and self.minH[0]<num:
            heapq.heappush(self.minH,num)
        else:
            heapq.heappush(self.maxH,-1*num)
        if len(self.maxH)>len(self.minH)+1:
            val=heapq.heappop(self.maxH)
            heapq.heappush(self.minH,-1*val)
        if len(self.minH)>len(self.maxH)+1:
            val=-1*heapq.heappop(self.minH)
            heapq.heappush(self.maxH,val)    
    def findMedian(self) -> float:
        if len(self.minH)>len(self.maxH):
            return self.minH[0]
        elif len(self.maxH)>len(self.minH):
            return -1*self.maxH[0]
        return (-1*self.maxH[0]+self.minH[0])/2
            
        
        