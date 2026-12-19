class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        points.sort(key=lambda p: (p[0] - 0)**2 + (p[1] - 0)**2)

        return points[:k]