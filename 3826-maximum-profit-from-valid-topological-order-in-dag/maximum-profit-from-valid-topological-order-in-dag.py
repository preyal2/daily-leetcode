from functools import cache

class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        order = sorted(range(n), key=score.__getitem__)
        rank = [0] * n

        for i, u in enumerate(order):
            rank[u] = i

        weights = [score[u] for u in order]
        after = [0] * n

        for u, v in edges:
            after[rank[u]] |= 1 << rank[v]

        # Compute all reachable successors
        for mid in range(n):
            bit = 1 << mid
            for u in range(n):
                if after[u] & bit:
                    after[u] |= after[mid]

        # Precompute candidate pruning masks
        keep = [0] * n

        for i in range(n):
            bit = 1 << i

            if after[i] & bit:
                return -1

            for j in range(i + 1, n):
                if not (after[j] & bit):
                    keep[i] |= after[j]

        @cache
        def dp(mask):
            if not mask:
                return 0

            pos = mask.bit_count()
            choices = mask
            best = -1

            while choices:
                i = choices.bit_length() - 1
                bit = 1 << i
                choices ^= bit

                if after[i] & mask:
                    continue

                value = pos * weights[i] + dp(mask ^ bit)

                if value > best:
                    best = value

                choices &= keep[i]

            return best

        result = dp((1 << n) - 1)
        dp.cache_clear()
        return result