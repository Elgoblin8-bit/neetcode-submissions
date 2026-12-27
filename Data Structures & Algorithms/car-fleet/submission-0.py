class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        pairs = [(pos, speed) for pos, speed in zip(position, speed)]
        pairs.sort(reverse=True)
        stack = []

        for p,s in pairs:
            time = (target - p) / s
            if not stack:
                stack.append(time)

            if time <= stack[-1]:
                continue
            stack.append(time)

        result = len(stack)
        return result


            
            
        

            
         