""" "
This is a practice file for the medium problems in the LeetCode.
"""

import heapq
from typing import List, Optional
from Easy_prac import ListNode


class TreeNode:
    # DSA: Binary Tree, Node Initialization
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Node:
    # DSA: Linked List, Random Pointer
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solutions2:
    # region Arrays, sorting and permutations

    # DSA: Array, Prefix and Suffix Products
    def productExceptSelf(self, nums):
        """
        Given an integer array nums, return an array output such that output[i] is equal to the product of all the elements of nums except nums[i].
        Solve it without division and in O(n) time complexity.
        """
        # uses two arrays to store the product of all elements to the left and right of the current element
        n = len(nums)
        left = [1] * n
        right = [1] * n
        for i in range(1, n):
            left[i] = left[i - 1] * nums[i - 1]
        for i in range(n - 2, -1, -1):  # iterate backwards
            right[i] = right[i + 1] * nums[i + 1]
        return [left[i] * right[i] for i in range(n)]

    # DSA: Array, Sorting, Three-Way Partitioning (Dutch National Flag)
    def sortColors(self, nums) -> None:
        """
        Given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same
        color are adjacent, with the colors in the order red, white, and blue.
        """
        # One pass partitions the array into red, white, and blue regions.
        red = white = 0
        blue = len(nums) - 1
        while white <= blue:
            if nums[white] == 0:
                nums[white], nums[red] = nums[red], nums[white]
                red += 1
                white += 1
            elif nums[white] == 1:
                white += 1
            else:
                nums[white], nums[blue] = nums[blue], nums[white]
                blue -= 1

    # DSA: Array, Greedy, Lexicographic Permutations, Suffix Reversal
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Rearranges numbers into the lexicographically next greater permutation of numbers.
        If such an arrangement is not possible, it must rearrange it as the lowest possible order (i.e., sorted in ascending order).
        The replacement must be in-place and use only constant extra memory.
        """
        i = len(nums) - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            j = len(nums) - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1 :] = reversed(nums[i + 1 :])

    # DSA: Array, Sorting, Bit Manipulation (AND)
    def sortPermutations(self, nums: List[int]) -> int:
        """
        Given an array nums of length n, where nums is a permutation of the first n positive integers,
        return the max value of k such that array can be sorted in non-decreasing order using any number of such swaps.
        Elements can only be swapped at indices i and j only if nums[i] AND nums[j] == k.
        """
        if sorted(nums) == nums:
            return 0
        k = -1
        for i, num in enumerate(nums):
            if num != i:
                k &= num
        return k

    # endregion

    # region Strings, hash maps and sorting

    # DSA: String, Hash Map, Suffix Counting
    def subdomainVisits(self, cpdomains: list[str]) -> list[str]:
        """
        Given a list of count-paired domains, return the count of visits for each subdomain.
        """
        count_dict = {}
        for domains in cpdomains:
            count, domain = domains.split()
            count = int(count)
            subdomains = domain.split(".")
            for i in range(len(subdomains)):
                subdomain = ".".join(subdomains[i:])
                count_dict[subdomain] = count_dict.get(subdomain, 0) + count
        return [f"{count} {subdomain}" for subdomain, count in count_dict.items()]

    # DSA: String, Hash Map, Sorting
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        Given an array of strings, group the anagrams together.
        """
        anagrams = {}  # initialize the dictionary to hold anagram groups
        for s in strs:
            sorted_s = "".join(sorted(s))
            if sorted_s not in anagrams:
                anagrams[sorted_s] = []
            anagrams[sorted_s].append(s)
        return list(anagrams.values())

    # DSA: String, Partitioning, Custom Key Sorting
    def reorderLogFiles(self, logs: list[str]) -> list[str]:
        """
        Given an array of logs, reorder them so that all the letter-logs come before any digit-log.
        The letter-logs are ordered lexicographically by content, and the digit-logs remain in their original order.
        """
        letter_logs = []
        digit_logs = []
        for log in logs:
            if log.split()[1].isdigit():
                digit_logs.append(log)
            else:
                letter_logs.append(log)

        letter_logs.sort(key=lambda x: (x.split()[1:], x.split()[0]))
        return letter_logs + digit_logs

    # DSA: String, Sorting, Minimum and Maximum Positions
    def minOperations(self, s: str) -> int:
        """
        Given string s consisting of lowercase English letters, return the min number of operations required to make s sorted in non-descending order.
        """
        if s == "".join(sorted(s)):
            return 0
        if len(s) <= 2:
            return -1

        mn = min(s)
        mx = max(s)

        if s[0] == mn or s[-1] == mx:
            return 1
        if mn in s[:-1] or mx in s[1:]:
            return 2
        return 3

    # endregion

    # region Math and number theory

    # DSA: String, Slicing, Digit Reversal, Overflow Check
    def reverseInt(self, x: int) -> int:
        """
        Given a 32-bit signed integer, reverse digits of an integer.
        """
        sign = -1 if x < 0 else 1
        reversed_int = int(str(abs(x))[::-1])
        result = sign * reversed_int
        if result < -(2**31) or result > 2**31 - 1:
            return 0
        return result

    # DSA: Number Theory, Sieve of Eratosthenes
    def countPrimes(self, n: int) -> int:
        """
        Count the number of prime numbers less than a non-negative number, n.
        """
        if n < 2:
            return 0
        is_prime = [True] * n
        is_prime[0] = is_prime[1] = False
        for i in range(2, int(n**0.5) + 1):
            if is_prime[i]:
                for j in range(i * i, n, i):
                    is_prime[j] = False
        return sum(is_prime)

    # endregion

    # region Two pointers and sliding windows

    # DSA: Array, Sorting, Two Pointers
    def threeSum(self, nums):
        """
        Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k] such that i != j, i != k, and j != k,
        and nums[i] + nums[j] + nums[k] == 0.
        """
        # uses a two-pointer approach to find all unique triplets that sum to zero
        nums.sort()
        result = []
        for i in range(
            len(nums) - 2
        ):  # iterate through the array 0 to n-2 to avoid duplicates
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left, right = i + 1, len(nums) - 1  # set the left and right pointers
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    result.append([nums[i], nums[left], nums[right]])
                    while (
                        left < right and nums[left] == nums[left + 1]
                    ):  # skip duplicates
                        left += 1
                    while (
                        left < right and nums[right] == nums[right - 1]
                    ):  # skip duplicates
                        right -= 1
                    left += 1
                    right -= 1
        return result

    # DSA: Array, Two Pointers, Greedy
    def maxArea(self, height: List[int]) -> int:
        """
        Given integer array height representing the height of vertical lines, find the maximum area of water that can be contained between two lines.
        """
        left = 0
        right = len(height) - 1
        max_area = 0

        while left < right:
            width = right - left
            curr_area = width * min(height[left], height[right])
            max_area = max(max_area, curr_area)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return max_area

    # DSA: String, Sliding Window, Hash Map
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        Given a string s, find the length of the longest substring without duplicate characters.
        """
        # uses a sliding window approach to find the longest substring without duplicate characters
        start = 0
        max_length = 0
        char_index = {}
        for i, char in enumerate(s):
            if (
                char in char_index and char_index[char] >= start
            ):  # if the character is already in the window
                start = (
                    char_index[char] + 1
                )  # move the start of the window to the next character
                char_index[char] = i
            else:
                char_index[char] = i
                max_length = max(max_length, i - start + 1)  # update the maximum length
        return max_length

    # endregion

    # region Greedy and interval merging

    # DSA: Array, Greedy, Sum of Positive Differences
    def maxProfitII(self, prices: List[int]) -> int:
        """
        Given an array prices where prices[i] is the price of a given stock on the ith day.
        Find the maximum profit you can achieve. You may complete as many transactions as you like (i.e., buy one and sell one share of the stock multiple times).
        Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).
        """
        profit = 0
        for i in range(1, len(prices)):
            if prices[i] > prices[i - 1]:
                profit += prices[i] - prices[i - 1]
        return profit

    # DSA: Intervals, Greedy, Merging Overlaps
    def insertInterval(self, intervals, newInterval):
        """
        Given a list of non-overlapping intervals sorted by their start time, insert a new interval into the intervals (merge if necessary).
        """
        # uses a greedy approach to merge overlapping intervals
        result = []
        i = 0
        while i < len(intervals) and intervals[i][1] < newInterval[0]:
            result.append(intervals[i])
            i += 1
        while i < len(intervals) and intervals[i][0] <= newInterval[1]:
            newInterval = [
                min(newInterval[0], intervals[i][0]),
                max(newInterval[1], intervals[i][1]),
            ]
            i += 1
        result.append(newInterval)
        result.extend(intervals[i:])
        return result

    # DSA: Array, Dynamic Programming, Greedy
    def canJump(self, nums: list[int]) -> bool:
        """
        Given an array of non-negative integers nums, you are initially positioned at the first index of the array.
        Each element in the array represents your maximum jump length at that position.
        Determine if you are able to reach the last index.
        """
        max_reach = 0
        for i, jump in enumerate(nums):
            if i > max_reach:
                return False
            max_reach = max(max_reach, i + jump)
        return True

    # endregion

    # region Dynamic programming

    # DSA: Array, Dynamic Programming (DP), Kadane's Algorithm
    def maxSubArray(self, nums) -> int:
        """
        Given an integer array nums, find the contiguous subarray with the largest sum and return the sum.
        """
        # uses Kadane's algorithm to find the maximum subarray sum
        if not nums:
            return 0

        max_sum = current_sum = nums[0]
        for num in nums[1:]:  # start from the second element
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)
        return max_sum

    # DSA: Array, Dynamic Programming (DP), Take or Skip
    def rob(self, nums: List[int]) -> int:
        """
        Given an integer array nums representing the amount of money of each house,
        return the maximum amount of money you can rob tonight without alerting the police.
        """
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]
        dp = [0] * len(nums)
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        for i in range(2, len(nums)):
            dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])
        return dp[-1]

    # DSA: Dynamic Programming (DP), Subset Sum, 0/1 Knapsack
    def canPartition(self, nums) -> bool:
        """
        Given an integer array, return True if you can partition the array into two subsets such that the sum of the elements
        in both subsets is equal or false otherwise.
        """
        # uses dynamic programming concept
        total = sum(nums)
        if total % 2 == 1:  # if sum of all values is odd, return false
            return False

        target = (
            total // 2
        )  # determine what is sum in which both subsets should add up to
        dp = [False] * (target + 1)
        dp[0] = True  # base case - single value will always be true

        for n in nums:
            for i in range(len(dp) - 1, n - 1, -1):
                if dp[i]:
                    continue
                if dp[i - n]:
                    dp[i] = True
                if dp[-1]:
                    return True
        return False

    # endregion

    # region Stacks, monotonic stacks and heaps

    # DSA: Array, Stack, Simulation
    def buildArray(self, target: List[int], n: int) -> List[str]:
        """
        Given a target array and an integer n, return a list of operations to build the target array.
        """
        result = []
        current = 1
        for num in target:
            while current < num:
                result.append("Push")
                result.append("Pop")
                current += 1
            result.append("Push")
            current += 1
        return result

    # DSA: Stack, Postfix Expression Evaluation
    def evalRPN(self, tokens: List[str]) -> int:
        """
        Given an arry of string tokens representing an arithmetic expression in Reverse Polish Notation, evaluate the expression.
        Return an integer that represents the value of the expression.
        """
        stack = []
        for token in tokens:
            if token in {"+", "-", "*", "/"}:
                b = stack.pop()  # second operand
                a = stack.pop()  # first operand
                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                elif token == "/":
                    stack.append(int(a / b))
            else:
                stack.append(int(token))  # base case

        return stack[0]

    # DSA: Stack, Call Stack Simulation
    def exclusiveTime(self, n: int, logs: List[str]) -> List[int]:
        """
        Given the number of functions n and a list of logs representing function calls, return the exclusive time of each function.
        """
        result = [0] * n
        stack = []
        prev_time = 0

        for log in logs:
            func_id, typ, timestamp = log.split(":")
            func_id, timestamp = int(func_id), int(timestamp)

            if stack:
                result[stack[-1]] += timestamp - prev_time

            if typ == "start":
                stack.append(func_id)
                prev_time = timestamp
            else:
                result[stack.pop()] += 1
                prev_time = timestamp + 1

        return result

    # DSA: Array, Monotonic Stack, Next Greater Element
    def dailyTemperature(self, temperatures: List[int]) -> List[int]:
        """
        Given a list of daily temperatures, return a list such that for each day in the input, tells you how many days you would have to wait until a warmer temperature.
        """
        answer = [0] * len(temperatures)
        stack = []
        for i, temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                prev = stack.pop()
                answer[prev] = i - prev  # calculate the number of days to wait
            stack.append(i)
        return answer

    # DSA: Heap, Top K, Squared Euclidean Distance
    def kClosest(self, points, k: int):
        """
        Given an array of points in the plane and an integer k, return the k closest points to the origin (0, 0).
        """
        # uses a heap to find the k closest points
        return heapq.nsmallest(
            k, points, lambda x: x[0] ** 2 + x[1] ** 2
        )  # returns the k smallest elements from the points list based on the distance from the origin

    # endregion

    # region Linked lists

    # DSA: Linked List, Math, Addition with Carry
    def addTwoNumbers(
        self, l1: ListNode | None, l2: ListNode | None
    ) -> ListNode | None:
        """
        You are given two non-empty linked lists representing two non-negative integers. The digits are stored in reverse order, and each of their nodes contains a single digit. Add the two numbers and return the sum as a linked list.
        You may assume the two numbers do not contain any leading zero, except the number 0 itself.
        """
        dummy = ListNode(0)
        current = dummy
        carry = 0
        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            total = val1 + val2 + carry
            carry = total // 10
            current.next = ListNode(total % 10)
            current = current.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        return dummy.next

    # DSA: Linked List, Hash Map, Deep Copy
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        """
        Given a linked list where each node contains an additional random pointer which could point to any node in the list or null, return a deep copy of the list.
        """
        if not head:
            return None
        old_to_new = {}
        current = head
        while current:
            old_to_new[current] = Node(current.val)
            current = current.next
        current = head
        while current:
            old_to_new[current].next = old_to_new.get(current.next)
            old_to_new[current].random = old_to_new.get(current.random)
            current = current.next
        return old_to_new[head]

    # endregion

    # region Binary trees and BSTs

    # DSA: Binary Tree, BFS (Level Order), Queue
    def levelOrder(self, root: TreeNode):
        """
        Given a binary tree, return the level order traversal of its nodes' values.
        """
        # uses a breadth-first search approach to traverse the tree level by level
        if not root:  # if the tree is empty
            return []
        result = []
        queue = [root]
        while queue:
            level = []
            for i in range(len(queue)):
                node = queue.pop(0)
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level)
        return result

    # DSA: Binary Tree, BFS (Level Order), Queue
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        """
        Given a binary tree, return the values of the nodes visible from the right side.
        """
        if not root:
            return []
        result = []
        queue = [root]
        while queue:
            level_length = len(queue)
            for i in range(level_length):
                node = queue.pop(0)
                if i == level_length - 1:
                    result.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return result

    # DSA: Binary Search Tree (BST), DFS (Inorder), Recursion
    def isValidBST(self, root) -> bool:
        """
        Given the root of binary tree, determine if it is a valid BST.
        """

        # helper function with base case - recursively returns node values until it reaches the end
        # DSA: Binary Tree, DFS (Inorder), Recursion
        def inorderTraversal(node):
            if not node:
                return []
            return (
                inorderTraversal(node.left) + [node.val] + inorderTraversal(node.right)
            )

        inorder = inorderTraversal(root)
        for i in range(1, len(inorder)):
            if inorder[i] <= inorder[i - 1]:
                return False
        return True

    # DSA: Binary Search Tree (BST), Lowest Common Ancestor, Iterative Search
    def lowestCommonAncestor(
        self, root: "TreeNode", p: "TreeNode", q: "TreeNode"
    ) -> "TreeNode":
        """
        Given a binary search tree (BST), find the lowest common ancestor (LCA) of two given nodes in the BST.
        """
        # uses the property of a binary search tree to find the lowest common ancestor
        while root:
            if p.val < root.val > q.val:
                root = root.left
            elif p.val > root.val < q.val:
                root = root.right
            else:
                return root

    # endregion

    # region Graphs and grids: DFS and BFS

    # DSA: Graph, DFS, Hash Map, Deep Copy
    def cloneGraph(self, node: "Node") -> "Node":
        """
        Given a reference of a node in a connected undirected graph, return a deep copy (clone) of the graph.
        """
        # uses a depth-first search approach to clone the graph
        if not node:
            return None
        visited = {}
        return self.clone(node, visited)

    # DSA: Graph, DFS, Recursion, Hash Map
    def clone(self, node, visited):
        if node in visited:
            return visited[node]
        clone_node = Node(node.val, [])
        visited[node] = clone_node
        for neighbor in node.neighbors:
            clone_node.neighbors.append(self.clone(neighbor, visited))
        return clone_node

    # DSA: Matrix, Graph, DFS, Connected Components
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        Given a 2D grid map of '1's (land) and '0's (water), count the number of islands.
        An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically.
        You may assume all four edges of the grid are all surrounded by water.
        """
        if not grid:
            return 0

        # use dfs to traverse through the grid and mark visited lands
        # DSA: Matrix, DFS, Recursion, Flood Fill
        def dfs(i, j):
            if (
                i < 0
                or i >= len(grid)
                or j < 0
                or j >= len(grid[0])
                or grid[i][j] == "0"
            ):
                return
            grid[i][j] = "0"
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    dfs(i, j)
                    count += 1
        return count

    # DSA: Matrix, Graph, Multi-Source BFS, Queue, Shortest Path
    def updateMatrix(self, mat):
        """
        Given a m x n binary matrix mat, return the distance of the nearest 0 for each cell.
        """
        # uses a breadth-first search approach to find the distance of the nearest 0
        m, n = len(mat), len(mat[0]) if mat else 0
        queue = []  # queue to store the indices of cells with 0
        for i in range(m):  # iterate through the matrix to find cells with 0
            for j in range(n):
                if mat[i][j] == 0:
                    queue.append((i, j))
                else:
                    mat[i][j] = float("inf")

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while queue:
            i, j = queue.pop(0)
            for di, dj in directions:
                ni, nj = i + di, j + dj
                if (
                    0 <= ni < m and 0 <= nj < n and mat[ni][nj] > mat[i][j] + 1
                ):  # update the distance if it is shorter
                    mat[ni][nj] = mat[i][j] + 1
                    queue.append((ni, nj))
        return mat

    # endregion

    # region Matrix and nested array traversal

    # DSA: Matrix, Spiral Traversal, Shrinking Boundaries
    def spiralOrder(self, matrix):
        """
        Given a matrix, return all elements of the matrix in spiral order.
        """
        result = []
        if not matrix or not matrix[0]:
            return result
        top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
        while top <= bottom and left <= right:
            for j in range(left, right + 1):
                result.append(matrix[top][j])
            top += 1
            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1
            if top <= bottom:
                for j in range(right, left - 1, -1):
                    result.append(matrix[bottom][j])
                bottom -= 1
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1
        return result

    # DSA: Matrix, Hash Map, Diagonal Traversal
    def findDiagonalOrder(self, matrix: List[List[int]]) -> List[int]:
        """
        Given a matrix, return all elements of the matrix in diagonal order.
        """
        d = {}
        # loop through matrix
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                # if no entry in dictionary for sum of indices aka the diagonal, create one
                if i + j not in d:
                    d[i + j] = [matrix[i][j]]
                else:
                    # If you've already passed over this diagonal, keep adding elements to it!
                    d[i + j].append(matrix[i][j])
        # we're done with the pass, let's build our answer array
        ans = []
        # look at the diagonal and each diagonal's elements
        for entry in d.items():
            # each entry looks like (diagonal level (sum of indices), [elem1, elem2, elem3, ...])
            # snake time, look at the diagonal level
            if entry[0] % 2 == 0:
                # Here we append in reverse order because its an even numbered level/diagonal.
                [ans.append(x) for x in entry[1][::-1]]
            else:
                [ans.append(x) for x in entry[1]]
        return ans

    # DSA: Nested Array, DFS, Recursion, Running Maximum
    def maxInteger(self, nums: List[int]) -> int:
        """
        Given a list of integers in a nested array, find the max integer
        """
        max_val = 0
        for num in nums:
            if isinstance(num, list):
                max_val = max(max_val, self.maxInteger(num))
            else:
                max_val = max(max_val, num)
        return max_val

    # DSA: Matrix, Hash Set, Duplicate Detection
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        """
        Given a 9x9 Sudoku board, determine if it is valid.
        Only the filled cells need to be validated according to the rules of Sudoku.
        """
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if (board[i][j] in rows[i] or
                    board[i][j] in cols[j] or
                    board[i][j] in boxes[(i // 3) * 3 + j // 3]):
                    return False
                rows[i].add(board[i][j])
                cols[j].add(board[i][j])
                boxes[(i // 3) * 3 + j // 3].add(board[i][j])
        return True

    # endregion

    # region Backtracking

    # DSA: String, Backtracking, DFS
    def generateParentheses(self, n: int):
        """
        Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.
        """

        # uses a recursive approach to generate all combinations of well-formed parentheses
        result = []
        self.generate("", n, n, result)
        return result

    # DSA: Backtracking, DFS, Recursion, Pruning
    def generate(self, s, left, right, result):
        if left == 0 and right == 0:
            result.append(s)
            return
        if left > 0:
            self.generate(s + "(", left - 1, right, result)
        if right > left:
            self.generate(s + ")", left, right - 1, result)

    # DSA: Array, Backtracking, DFS, Permutations
    def permute(self, nums: List[int]) -> List[List[int]]:
        """
        Given an array nums of distinct integers, return all possible permuatations.
        """
        result = []

        # DSA: Backtracking, DFS, Recursion
        def findCombos(path, remaining):
            if not remaining:
                result.append(path)
                return
            for i in range(len(remaining)):
                findCombos(path + [remaining[i]], remaining[:i] + remaining[i + 1 :])

        findCombos([], nums)
        return result

    # endregion


class DataStream:
    """
    DataStream class to handle a stream of data and provide operations on it.
    """

    # DSA: Data Stream, Run Length Counting
    def __init__(self, value: int, k: int):
        self.value = value
        self.k = k
        self.counter = 0

    # DSA: Data Stream, Run Length Counting
    def consec(self, num: int) -> bool:
        """
        Add a number to data stream and check if last k int are equal to value.
        """
        if num == self.value:
            self.counter += 1
        else:
            self.counter = 0
        return self.counter >= self.k


class LRUCache:
    """
    Design and implement a data structure for Least Recently Used (LRU) cache.
    """

    # DSA: LRU Cache, Hash Map, List
    def __init__(self, capacity: int):
        """
        Initialize the LRU cache with positive size capacity
        """
        self.capacity = capacity
        self.cache = {}  # track key-value pairs
        self.order = []  # track usage order

    # DSA: LRU Cache, Hash Map, Recency Tracking
    def get(self, key: int) -> int:
        """
        Retrieve the value of the key if it exists in the cache, otherwise return -1.
        """
        if key in self.cache:
            self.order.remove(key)
            self.order.append(key)
            return self.cache[key]
        return -1

    # DSA: LRU Cache, Hash Map, Least Recently Used Eviction
    def put(self, key: int, value: int) -> None:
        """
        Update the value of the key if it exists, otherwise add the key-value pair to the cache.
        If the cache exceeds its capacity, evict the least recently used item.
        """
        if key in self.cache:
            self.order.remove(key)
        elif len(self.cache) >= self.capacity:
            lru_key = self.order.pop(0)
            del self.cache[lru_key]
        self.cache[key] = value
        self.order.append(key)


class MinStack:
    """
    Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.
    """

    # DSA: Stack, Auxiliary Minimum Stack
    def __init__(self):
        """
        Initialize the MinStack.
        """
        self.min_stack = []
        self.stack = []  # Main stack to store all elements

    # DSA: Stack, Running Minimum
    def push(self, x: int) -> None:
        """
        Push element x onto the stack.
        """
        self.stack.append(x)
        if not self.min_stack or x <= self.min_stack[-1]:
            self.min_stack.append(x)
        else:
            self.min_stack.append(self.min_stack[-1])

    # DSA: Stack, Synchronized Pop
    def pop(self) -> None:
        """
        Remove the element on top of the stack.
        """
        if self.stack:
            self.stack.pop()
            self.min_stack.pop()

    # DSA: Stack, Top Lookup
    def top(self) -> Optional[int]:
        """
        Get the top element of the stack.
        """
        if self.stack:
            return self.stack[-1]
        return None

    # DSA: Stack, Minimum Lookup
    def getMin(self) -> Optional[int]:
        """
        Retrieve the minimum element in the stack.
        """
        if self.min_stack:
            return self.min_stack[-1]
        return None
