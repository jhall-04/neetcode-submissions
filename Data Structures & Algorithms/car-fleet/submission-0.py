class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append((position[i], speed[i]))
        cars.sort(key=lambda x: x[0])
        stack = [0]
        for car in cars:
            arrival = (target - car[0]) / car[1]
            while stack and arrival >= stack[-1]:
                stack.pop(-1)
            stack.append(arrival)
        return len(stack)


        