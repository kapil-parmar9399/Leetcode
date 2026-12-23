class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        count=0

        for i in range(len(flowerbed)):
            current=flowerbed[i]

            left=flowerbed[i-1] if i >0 else 0
            right=flowerbed[i+1] if i < len(flowerbed)-1 else 0


            if current == 0 and left == 0 and right == 0:
                flowerbed[i] = 1
                count += 1

        return count >= n