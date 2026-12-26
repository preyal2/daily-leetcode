from itertools import compress

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = bytearray(101)

        for x in bulbs:
            on[x] = not on[x]

        return list(compress(range(101), on))