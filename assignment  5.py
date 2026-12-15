# Q1. Find the second-largest unique element in an array
# without using sort() or max().

arr = [10, 5, 20, 8, 20]

largest = second = None

for num in arr:
    if largest is None or num > largest:
        second = largest
        largest = num
    elif num != largest and (second is None or num > second):
        second = num

print("Second largest:", second)

# Q2. Find all pairs in an array whose sum equals a given target.

arr = [1, 5, 7, -1, 5]
target = 6

seen = set()
pairs = set()

for num in arr:
    needed = target - num

    if needed in seen:
        pairs.add(tuple(sorted((num, needed))))

    seen.add(num)

print("Pairs:", sorted(pairs))

# Q3. Move all zeros to the end of an array without
# changing the order of other elements.

arr = [0, 1, 0, 3, 12]

result = []

for num in arr:
    if num != 0:
        result.append(num)

zeros = len(arr) - len(result)

result.extend([0] * zeros)

print("Updated array:", result)

# Q4. Find the missing number from an array containing
# numbers from 1 to N.

arr = [1, 2, 4, 5]
n = 5

expected_sum = n * (n + 1) // 2

actual_sum = sum(arr)

missing = expected_sum - actual_sum

print("Missing number:", missing)

# Q5. Find all duplicate elements in a list without
# using nested loops.

arr = [1, 2, 3, 2, 4, 1, 5]

seen = set()
duplicates = set()

for num in arr:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)

print("Duplicate elements:", duplicates)

# Q6. Find the first non-repeating character in a string.

text = "swiss"

count = {}

for char in text:
    count[char] = count.get(char, 0) + 1

for char in text:
    if count[char] == 1:
        print("First non-repeating character:", char)
        break
else:
    print("No non-repeating character found")

# Q7. Check whether two strings are anagrams
# without using sorted().

str1 = "listen"
str2 = "silent"

if len(str1) != len(str2):
    print("Not Anagrams")

else:
    count = {}

    for char in str1:
        count[char] = count.get(char, 0) + 1

    for char in str2:
        if char not in count:
            break

        count[char] -= 1

    else:
        if all(value == 0 for value in count.values()):
            print("Anagrams")
        else:
            print("Not Anagrams")

# Q8. Merge two sorted arrays without using sort().

arr1 = [1, 3, 5]
arr2 = [2, 4, 6]

i = 0
j = 0

merged = []

while i < len(arr1) and j < len(arr2):

    if arr1[i] <= arr2[j]:
        merged.append(arr1[i])
        i += 1

    else:
        merged.append(arr2[j])
        j += 1

merged.extend(arr1[i:])
merged.extend(arr2[j:])

print("Merged array:", merged)

# Q9. Rotate an array to the right by K positions.

arr = [1, 2, 3, 4, 5]
k = 2

k = k % len(arr)

result = arr[-k:] + arr[:-k] if k else arr[:]

print("Rotated array:", result)

# Q10. Find the intersection of two arrays,
# including duplicate occurrences.

arr1 = [1, 2, 2, 3]
arr2 = [2, 2, 2, 3]

count = {}

for num in arr1:
    count[num] = count.get(num, 0) + 1

result = []

for num in arr2:
    if count.get(num, 0) > 0:
        result.append(num)
        count[num] -= 1

print("Intersection:", result)

# Q11. Find the maximum sum of a contiguous subarray.

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

current_sum = arr[0]
max_sum = arr[0]

for num in arr[1:]:

    current_sum = max(num, current_sum + num)

    max_sum = max(max_sum, current_sum)

print("Maximum subarray sum:", max_sum)

# Q12. Find the longest substring without repeating characters.

text = "abcabcbb"

last_seen = {}
left = 0
longest = ""

for right, char in enumerate(text):

    if char in last_seen and last_seen[char] >= left:
        left = last_seen[char] + 1

    last_seen[char] = right

    if right - left + 1 > len(longest):
        longest = text[left:right + 1]

print("Longest substring:", longest)

# Q13. Find the longest common prefix among multiple strings.

words = ["flower", "flow", "flight"]

prefix = words[0]

for word in words[1:]:

    while not word.startswith(prefix):
        prefix = prefix[:-1]

        if prefix == "":
            break

print("Longest common prefix:", prefix)

# Q14. Group a list of strings into anagram groups.

words = ["eat", "tea", "tan", "ate", "nat", "bat"]

groups = {}

for word in words:

    key = "".join(sorted(word))

    if key not in groups:
        groups[key] = []

    groups[key].append(word)

print("Anagram groups:")

for group in groups.values():
    print(group)

# Q15. Find the Kth largest element in an unsorted array.

arr = [3, 2, 1, 5, 6, 4]
k = 2

import heapq

heap = []

for num in arr:

    heapq.heappush(heap, num)

    if len(heap) > k:
        heapq.heappop(heap)

print("Kth largest element:", heap[0])

# Q16. Check whether a given string contains
# balanced parentheses using a stack.

text = "{[()]}"

stack = []

matching = {
    ')': '(',
    '}': '{',
    ']': '['
}

for char in text:

    if char in "({[":
        stack.append(char)

    elif char in ")}]":

        if not stack or stack.pop() != matching[char]:
            print("Not Balanced")
            break

else:
    if len(stack) == 0:
        print("Balanced")
    else:
        print("Not Balanced")

# Q17. Find all subarrays whose sum equals a given target.

arr = [1, 2, 3, -2, 2]
target = 3

prefix_positions = {0: [-1]}
prefix_sum = 0
result = []

for i, num in enumerate(arr):

    prefix_sum += num
    needed = prefix_sum - target

    if needed in prefix_positions:
        for start in prefix_positions[needed]:
            result.append(arr[start + 1:i + 1])

    prefix_positions.setdefault(prefix_sum, []).append(i)

print("Subarrays:", result)

# Q18. Merge overlapping intervals in a list.

intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]

intervals.sort(key=lambda x: x[0])

merged = [list(intervals[0])]

for start, end in intervals[1:]:

    if start <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], end)

    else:
        merged.append([start, end])

print("Merged intervals:", merged)

# Q19. Search for an element in a rotated sorted array.

arr = [4, 5, 6, 7, 0, 1, 2]
target = 0

left = 0
right = len(arr) - 1

while left <= right:

    mid = (left + right) // 2

    if arr[mid] == target:
        print("Element found at index:", mid)
        break

    if arr[left] <= arr[mid]:

        if arr[left] <= target < arr[mid]:
            right = mid - 1
        else:
            left = mid + 1

    else:

        if arr[mid] < target <= arr[right]:
            left = mid + 1
        else:
            right = mid - 1

else:
    print("Element not found")

# Q20. Find the longest consecutive sequence
# in an unsorted array.

arr = [100, 4, 200, 1, 3, 2]

numbers = set(arr)
longest = 0

for num in numbers:

    if num - 1 not in numbers:

        current = num
        length = 1

        while current + 1 in numbers:
            current += 1
            length += 1

        longest = max(longest, length)

print("Longest consecutive sequence length:", longest)

# Q21. Find the trapped rainwater between elevation bars.

heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]

left = 0
right = len(heights) - 1

left_max = 0
right_max = 0
water = 0

while left < right:

    if heights[left] <= heights[right]:

        left_max = max(left_max, heights[left])

        water += left_max - heights[left]

        left += 1

    else:

        right_max = max(right_max, heights[right])

        water += right_max - heights[right]

        right -= 1

print("Trapped rainwater:", water)

# Q22. Find the median of two sorted arrays
# in O(log(m+n)) time.

def find_median(nums1, nums2):

    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    m = len(nums1)
    n = len(nums2)

    left_size = (m + n + 1) // 2

    low = 0
    high = m

    while low <= high:

        i = (low + high) // 2
        j = left_size - i

        left1 = float("-inf") if i == 0 else nums1[i - 1]
        right1 = float("inf") if i == m else nums1[i]

        left2 = float("-inf") if j == 0 else nums2[j - 1]
        right2 = float("inf") if j == n else nums2[j]

        if left1 <= right2 and left2 <= right1:

            if (m + n) % 2:
                return max(left1, left2)

            return (max(left1, left2) + min(right1, right2)) / 2

        elif left1 > right2:
            high = i - 1

        else:
            low = i + 1


print(find_median([1, 3], [2]))

# Q23. Find the maximum product of a contiguous subarray.

arr = [2, 3, -2, 4]

max_product = arr[0]
min_product = arr[0]
answer = arr[0]

for num in arr[1:]:

    if num < 0:
        max_product, min_product = min_product, max_product

    max_product = max(num, max_product * num)

    min_product = min(num, min_product * num)

    answer = max(answer, max_product)

print("Maximum product:", answer)

# Q24. Find the smallest missing positive integer
# from an unsorted array.

arr = [3, 4, -1, 1]

numbers = set(arr)

missing = 1

while missing in numbers:
    missing += 1

print("Smallest missing positive:", missing)

# Q25. Count the number of subarrays whose sum equals K.

arr = [1, 1, 1]
k = 2

prefix_count = {0: 1}

prefix_sum = 0
count = 0

for num in arr:

    prefix_sum += num

    needed = prefix_sum - k

    count += prefix_count.get(needed, 0)

    prefix_count[prefix_sum] = prefix_count.get(prefix_sum, 0) + 1

print("Number of subarrays:", count)

# Q26. Find the longest increasing subsequence in an array.

arr = [10, 9, 2, 5, 3, 7, 101, 18]

dp = [1] * len(arr)

for i in range(len(arr)):

    for j in range(i):

        if arr[i] > arr[j]:

            dp[i] = max(dp[i], dp[j] + 1)

print("Length of longest increasing subsequence:", max(dp))

# Q27. Solve the Coin Change problem using dynamic programming.
# Find the minimum number of coins needed to make the amount.

coins = [1, 2, 5]
amount = 11

dp = [float("inf")] * (amount + 1)

dp[0] = 0

for i in range(1, amount + 1):

    for coin in coins:

        if coin <= i:

            dp[i] = min(dp[i], dp[i - coin] + 1)

if dp[amount] == float("inf"):
    print("Change not possible")
else:
    print("Minimum coins required:", dp[amount])
# Q28. Solve the Word Break problem using dynamic programming.

text = "leetcode"

word_dictionary = ["leet", "code"]

word_set = set(word_dictionary)

dp = [False] * (len(text) + 1)

dp[0] = True

for end in range(1, len(text) + 1):

    for start in range(end):

        if dp[start] and text[start:end] in word_set:

            dp[end] = True
            break

print("Can be segmented:", dp[len(text)])

# Q29. Find the minimum number of jumps required
# to reach the last index.

arr = [2, 3, 1, 1, 4]

if len(arr) <= 1:
    print("Minimum jumps: 0")

elif arr[0] == 0:
    print("Cannot reach the last index")

else:

    jumps = 0
    current_end = 0
    farthest = 0

    for i in range(len(arr) - 1):

        if i > farthest:
            break

        farthest = max(farthest, i + arr[i])

        if i == current_end:

            jumps += 1
            current_end = farthest

            if current_end >= len(arr) - 1:
                break

    if current_end >= len(arr) - 1:
        print("Minimum jumps:", jumps)
    else:
        print("Cannot reach the last index")

# Q30. Find the maximum profit from buying and selling
# stocks with multiple transactions.

prices = [7, 1, 5, 3, 6, 4]

profit = 0

for i in range(1, len(prices)):

    if prices[i] > prices[i - 1]:

        profit += prices[i] - prices[i - 1]

print("Maximum profit:", profit)

# Q31. Implement an LRU Cache with O(1) time complexity
# for get() and put().

from collections import OrderedDict

class LRUCache:

    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):

        if key not in self.cache:
            return -1

        self.cache.move_to_end(key)

        return self.cache[key]

    def put(self, key, value):

        if self.capacity == 0:
            return

        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


cache = LRUCache(2)

cache.put(1, 10)
cache.put(2, 20)

print(cache.get(1))

cache.put(3, 30)

print(cache.get(2))

# Q32. Implement a Min Stack that supports push(), pop(),
# top() and getMin() in O(1).

class MinStack:

    def __init__(self):
        self.stack = []
        self.minimums = []

    def push(self, value):

        self.stack.append(value)

        if not self.minimums or value <= self.minimums[-1]:
            self.minimums.append(value)

    def pop(self):

        if not self.stack:
            return None

        value = self.stack.pop()

        if value == self.minimums[-1]:
            self.minimums.pop()

        return value

    def top(self):

        if not self.stack:
            return None

        return self.stack[-1]

    def getMin(self):

        if not self.minimums:
            return None

        return self.minimums[-1]


s = MinStack()

s.push(5)
s.push(2)
s.push(8)

print("Minimum:", s.getMin())
print("Top:", s.top())

s.pop()

print("Minimum after pop:", s.getMin())

# Q33. Find the number of islands in a 2D matrix using DFS.
# 1 represents land and 0 represents water.
# Horizontal and vertical connections form an island.

def number_of_islands(grid):

    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])

    visited = set()

    def dfs(r, c):

        if (r < 0 or r >= rows or
            c < 0 or c >= cols or
            grid[r][c] != 1 or
            (r, c) in visited):

            return

        visited.add((r, c))

        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    islands = 0

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == 1 and (r, c) not in visited:

                islands += 1

                dfs(r, c)

    return islands


matrix = [
    [1, 1, 0, 0],
    [0, 1, 0, 1],
    [0, 0, 1, 1]
]

print("Number of islands:", number_of_islands(matrix))

# Q33. Find the number of islands in a 2D matrix using DFS.
# 1 represents land and 0 represents water.
# Horizontal and vertical connections form an island.

def number_of_islands(grid):

    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])

    visited = set()

    def dfs(r, c):

        if (r < 0 or r >= rows or
            c < 0 or c >= cols or
            grid[r][c] != 1 or
            (r, c) in visited):

            return

        visited.add((r, c))

        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    islands = 0

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == 1 and (r, c) not in visited:

                islands += 1

                dfs(r, c)

    return islands


matrix = [
    [1, 1, 0, 0],
    [0, 1, 0, 1],
    [0, 0, 1, 1]
]

print("Number of islands:", number_of_islands(matrix))

# Q34. Find the shortest path in a weighted graph
# using Dijkstra's algorithm.
# Edge weights must be non-negative.

import heapq

def dijkstra(graph, start):

    distances = {node: float("inf") for node in graph}

    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, node = heapq.heappop(priority_queue)

        if current_distance > distances[node]:
            continue

        for neighbour, weight in graph[node]:

            if weight < 0:
                raise ValueError("Negative weights are not allowed")

            new_distance = current_distance + weight

            if new_distance < distances.get(neighbour, float("inf")):

                distances[neighbour] = new_distance

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbour)
                )

    return distances


graph = {
    'A': [('B', 4), ('C', 1)],
    'B': [('D', 1)],
    'C': [('B', 2), ('D', 5)],
    'D': []
}

print("Shortest distances:", dijkstra(graph, 'A'))

# Q35. Detect a cycle in a directed and undirected graph.

# Undirected graph cycle detection using DFS

def undirected_cycle(graph):

    visited = set()

    def dfs(node, parent):

        visited.add(node)

        for neighbour in graph[node]:

            if neighbour not in visited:

                if dfs(neighbour, node):
                    return True

            elif neighbour != parent:
                return True

        return False

    for node in graph:

        if node not in visited:

            if dfs(node, None):
                return True

    return False


# Directed graph cycle detection using DFS

def directed_cycle(graph):

    visited = set()
    path = set()

    def dfs(node):

        visited.add(node)
        path.add(node)

        for neighbour in graph.get(node, []):

            if neighbour not in visited:

                if dfs(neighbour):
                    return True

            elif neighbour in path:
                return True

        path.remove(node)

        return False

    for node in graph:

        if node not in visited:

            if dfs(node):
                return True

    return False


undirected = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1]
}

directed = {
    0: [1],
    1: [2],
    2: [0]
}

print("Undirected cycle:", undirected_cycle(undirected))
print("Directed cycle:", directed_cycle(directed))

# Q36. Implement topological sorting for a
# directed acyclic graph (DAG).

from collections import deque

def topological_sort(graph):

    indegree = {node: 0 for node in graph}

    for node in graph:

        for neighbour in graph[node]:

            indegree[neighbour] = indegree.get(neighbour, 0) + 1

    queue = deque()

    for node in indegree:

        if indegree[node] == 0:
            queue.append(node)

    result = []

    while queue:

        node = queue.popleft()

        result.append(node)

        for neighbour in graph.get(node, []):

            indegree[neighbour] -= 1

            if indegree[neighbour] == 0:
                queue.append(neighbour)

    if len(result) != len(indegree):
        raise ValueError("Graph contains a cycle")

    return result


graph = {
    5: [2, 0],
    4: [0, 1],
    2: [3],
    3: [1],
    0: [],
    1: []
}

print("Topological order:", topological_sort(graph))

# Q37. Solve the N-Queens problem using backtracking.
# Place N queens on an N x N chessboard so that
# no two queens attack each other.

def solve_n_queens(n):

    board = [["."] * n for _ in range(n)]

    solutions = []

    columns = set()
    diagonal1 = set()
    diagonal2 = set()

    def backtrack(row):

        if row == n:

            solutions.append(["".join(line) for line in board])
            return

        for col in range(n):

            if (col in columns or
                row - col in diagonal1 or
                row + col in diagonal2):

                continue

            board[row][col] = "Q"

            columns.add(col)
            diagonal1.add(row - col)
            diagonal2.add(row + col)

            backtrack(row + 1)

            board[row][col] = "."

            columns.remove(col)
            diagonal1.remove(row - col)
            diagonal2.remove(row + col)

    backtrack(0)

    return solutions


answers = solve_n_queens(4)

for solution in answers:
    for row in solution:
        print(row)
    print()

# Q38. Generate all permutations of a given string or array
# without duplicates.

def permutations(items):

    items = sorted(items)

    used = [False] * len(items)

    result = []
    current = []

    def backtrack():

        if len(current) == len(items):

            result.append(current.copy())
            return

        for i in range(len(items)):

            if used[i]:
                continue

            if i > 0 and items[i] == items[i - 1] and not used[i - 1]:
                continue

            used[i] = True
            current.append(items[i])

            backtrack()

            current.pop()
            used[i] = False

    backtrack()

    return result


print("Permutations:", permutations("aab"))

# Q39. Serialize and deserialize a binary tree.
# Serialization converts a tree into a string.
# Deserialization rebuilds the tree from that string.

class TreeNode:

    def __init__(self, value):

        self.val = value
        self.left = None
        self.right = None


class Codec:

    def serialize(self, root):

        values = []

        def preorder(node):

            if node is None:
                values.append("#")
                return

            values.append(str(node.val))

            preorder(node.left)
            preorder(node.right)

        preorder(root)

        return ",".join(values)

    def deserialize(self, data):

        values = iter(data.split(","))

        def build():

            value = next(values)

            if value == "#":
                return None

            node = TreeNode(int(value))

            node.left = build()
            node.right = build()

            return node

        return build()


# Creating a binary tree

root = TreeNode(1)

root.left = TreeNode(2)
root.right = TreeNode(3)

codec = Codec()

saved_tree = codec.serialize(root)

print("Serialized tree:", saved_tree)

new_tree = codec.deserialize(saved_tree)

print("Deserialized root:", new_tree.val)

# Q40. Find the lowest common ancestor of two nodes
# in a binary tree.
# Both target nodes are assumed to exist in the tree.

class TreeNode:

    def __init__(self, value):

        self.val = value
        self.left = None
        self.right = None


def lowest_common_ancestor(root, p, q):

    if root is None or root is p or root is q:
        return root

    left = lowest_common_ancestor(root.left, p, q)

    right = lowest_common_ancestor(root.right, p, q)

    if left is not None and right is not None:
        return root

    if left is not None:
        return left

    return right


# Creating a binary tree

root = TreeNode(3)

root.left = TreeNode(5)
root.right = TreeNode(1)

root.left.left = TreeNode(6)
root.left.right = TreeNode(2)

p = root.left
q = root.right

answer = lowest_common_ancestor(root, p, q)

print("Lowest Common Ancestor:", answer.val)
