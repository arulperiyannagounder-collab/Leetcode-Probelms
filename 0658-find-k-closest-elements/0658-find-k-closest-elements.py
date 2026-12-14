class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        out=[]
        for i in range(len(arr)):
            if len(out)<k:
                out.append(arr[i])
            elif abs(arr[i]-x)< abs(x-out[0]):
                out.remove(out[0])
                out.append(arr[i])
           
        return out