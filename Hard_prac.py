""" "
This is a practice file for the hard problems in the LeetCode.
"""

from typing import List, Optional
from collections import defaultdict, deque
import heapq
from Easy_prac import ListNode

"""
There is a directed weighted graph that consists of n nodes numbered from 0 to n - 1. 
The edges of the graph are initially represented by the given array edges where edges[i] = [fromi, toi, edgeCosti] meaning that there is an edge from fromi to toi with the cost edgeCosti.

Graph(int n, int[][] edges) initializes the object with n nodes and the given edges.

addEdge(int[] edge) adds an edge to the list of edges where edge = [from, to, edgeCost]. 
It is guaranteed that there is no edge between the two nodes before adding this one.

int shortestPath(int node1, int node2) returns the minimum cost of a path from node1 to node2. 
If no path exists, return -1. The cost of a path is the sum of the costs of the edges in the path.
"""


class Graph:
    # DSA: Directed Weighted Graph, Edge List
    def __init__(self, n: int, edges: List[List[int]]):
        self.n = n
        self.edges = edges

    # DSA: Directed Weighted Graph, Edge List Insertion
    def addEdge(self, edge: List[int]) -> None:
        self.edges.append(edge)

    # DSA: Graph, Adjacency List, Dijkstra's Shortest Path, Min Heap
    def shortestPath(self, node1: int, node2: int) -> int:
        graph = {i: [] for i in range(self.n)}
        for u, v, cost in self.edges:
            graph[u].append((v, cost))

        heap = [(0, node1)]
        dist = {i: float("inf") for i in range(self.n)}
        dist[node1] = 0

        while heap:
            d, u = heapq.heappop(heap)
            if u == node2:
                return d
            if d > dist[u]:
                continue
            for v, cost in graph[u]:
                if dist[u] + cost < dist[v]:
                    dist[v] = dist[u] + cost
                    heapq.heappush(heap, (dist[v], v))

        return -1


class Solutions3:
    # region Tree DFS and bitmasks

    # DSA: Tree, DFS, Bit Manipulation, Prefix XOR, Parity Masks
    def palindromePath(
        self, n: int, edges: list[list[int]], s: str, queries: list[list[int]]
    ) -> list[bool]:
        """
        Given a tree with n nodes numbered from 1 to n, represented by edges, and a string s where s[i] is the character at node i+1,
        determine for each query if the path between two nodes forms a palindrome.
        """
        int_mask = [0] * n
        for i, c in enumerate(s):
            int_mask[i] = 1 << (ord(c) - ord("a"))
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u - 1].append(v - 1)
            graph[v - 1].append(u - 1)

        # DSA: Tree, DFS, Recursion, Prefix XOR
        def dfs(node, parent):
            for neighbor in graph[node]:
                if neighbor == parent:
                    continue
                int_mask[neighbor] ^= int_mask[node]
                dfs(neighbor, node)

        dfs(0, -1)

        result = []
        for u, v in queries:
            u -= 1
            v -= 1
            path_mask = int_mask[u] ^ int_mask[v] ^ (1 << (ord(s[u]) - ord("a")))
            result.append(path_mask & (path_mask - 1) == 0)
        return result

    # endregion

    # region Linked lists

    # DSA: Linked List, In-Place Reversal, Pointer Manipulation
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        """
        Given a linked list, reverse the nodes of a linked list k at a time and return its modified list.
        k is a positive integer and is less than or equal to the length of the linked list.
        If the number of nodes is not a multiple of k then left-out nodes, in the end, should remain as it is.
        """
        if not head or k == 1:
            return head
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy

        while True:
            node = prev
            for _ in range(k):
                node = node.next
                if not node:
                    return dummy.next
            tail = prev.next
            curr = prev.next.next
            for _ in range(k - 1):
                next_temp = curr.next
                curr.next = prev.next
                prev.next = curr
                curr = next_temp
            tail.next = curr
            prev = tail

    # endregion

    # region Arrays: sorting, two pointers and monotonic stacks

    # DSA: Array, Sorting, Linear Scan
    def firstMissingPositive(self, nums) -> int:
        nums = [n for n in nums if n > 0]
        nums.sort()
        target = 1

        for n in nums:
            if n == target:
                target += 1
            elif n > target:
                return target
        return target

    # DSA: Array, Two Pointers, Running Maxima
    def trap(self, height) -> int:  # height is an array of integers
        """
        Given n non-negative integers representing an elevation map where the width of each bar is 1,
        compute how much water it can trap after raining.
        """
        # uses two pointers to keep track of the left and right bounds
        left = 0
        right = len(height) - 1
        left_max = 0  # keeps track of the maximum height of the left side
        right_max = 0  # keeps track of the maximum height of the right side
        total = 0  # keeps track of the total amount of water trapped
        while left < right:
            if height[left] < height[right]:
                if (
                    height[left] >= left_max
                ):  # if the current height is greater than the left_max, update the left_max
                    left_max = height[left]
                else:
                    total += (
                        left_max - height[left]
                    )  # add the difference between the left_max and the current height to the total

                left += 1
            else:
                if (
                    height[right] >= right_max
                ):  # if the current height is greater than the right_max, update the right_max
                    right_max = height[right]
                else:
                    total += right_max - height[right]

                right -= 1

        return total

    # DSA: Array, Monotonic Stack, Nearest Smaller Elements
    def largestRectangleArea(self, heights: List[int]) -> int:
        """
        Given an array of integers heights representing the histogram's bar height where the width of each bar is 1,
        return the area of the largest rectangle in the histogram.
        """
        # monotonic stack solution
        stack = []
        max_area = 0
        heights.append(0)  # append a sentinel value to the end of the heights array

        for i, height in enumerate(heights):
            while stack and height < heights[stack[-1]]:
                h = heights[stack.pop()]
                w = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, h * w)
            stack.append(i)

        return max_area

    # endregion

    # region Grid dynamic programming

    # DSA: Matrix, Dynamic Programming (DP), Grid Reversal
    def countPyramids(self, grid: list[list[int]]) -> int:
        """
        Given a 0-indexed m x n binary matrix grid representing the farmland, return the total number of pyramidal 
        and inverse pyramidal plots that can be found in grid.
        """
        if not grid or not grid[0]:
            return 0
        m, n = len(grid), len(grid[0])

        # DSA: Matrix, Dynamic Programming (DP), Bottom-Up Tabulation
        def countPyramidsInDirection(grid):
            """Count pyramids with the apex above the base."""
            count = 0
            # Every fertile cell, including those on the edges, supports height 1.
            dp = [row.copy() for row in grid]
            for i in range(m - 2, -1, -1):
                for j in range(1, n - 1):
                    if grid[i][j]:
                        dp[i][j] = 1 + min(dp[i + 1][j - 1], dp[i + 1][j], dp[i + 1][j + 1])
                        count += dp[i][j] - 1
            return count

        return countPyramidsInDirection(grid) + countPyramidsInDirection(grid[::-1])

    # endregion