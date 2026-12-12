class Solution:
    def pancakeSort(self, arr: list[int]) -> list[int]:
        
        res = []
        for size in range(len(arr), 1, -1):
            index = arr.index(size) # pehle bade element ka index nikalo
            if index == size - 1:
                continue
            
            if index != 0:  
                arr[:index+1] = arr[index::-1] # fir usko front pe lao
                res.append(index + 1)

            arr[:size] = arr[size-1::-1] # us bade element ko uske jagah pe sort kr do
            res.append(size)
        
        return res

            


