"""Illustrative Python 3. Work on small inputs."""
from collections import deque


def count_open(times, limit):
    """Count non-negative times at most limit. Negative means closed."""
    total = 0
    for time in times:
        if 0 <= time <= limit:
            total += 1
    return total


def steps(n):
    """Recursively sum integers from 1 through n, n >= 0."""
    if n == 0:
        return 0
    return n + steps(n - 1)


class Pass:
    """Base pass with a fixed extra cost."""
    def __init__(self, fee):
        self._fee = fee

    def cost(self, minutes):
        return minutes + self._fee


class ReturnPass(Pass):
    def cost(self, minutes):
        """Charge for twice the minutes but just one fee. Reuse Pass.cost."""
        return super().cost(2 * minutes)


def pick(weights, target):
    """Positive integers. Return first exact subset as list, include first then skip, or None."""
    def visit(i, remaining):
        if remaining == 0:
            return []
        if remaining < 0 or i == len(weights):
            return None
        tail = visit(i + 1, remaining - weights[i])
        if tail is not None:
            return [weights[i]] + tail
        return visit(i + 1, remaining)
    return visit(0, target)


def linear(a, key):
    """Scan left to right. Return first index or -1."""
    for i in range(len(a)):
        if a[i] == key:
            return i
    return -1


def binary(a, key):
    """Ascending distinct numbers. Halve the interval. Return index or -1."""
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == key:
            return mid
        if a[mid] < key:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def bubble(a):
    """Sort ascending in place, stopping after a swap-free pass. Return None."""
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if a[i] > a[i+1]:
                a[i], a[i+1] = a[i+1], a[i]
                swapped = True
        if not swapped:
            break


def insertion(a):
    """Sort ascending in place by inserting into a sorted prefix. Return None."""
    for i in range(1, len(a)):
        value = a[i]
        j = i
        while j > 0 and a[j-1] > value:
            a[j] = a[j-1]
            j -= 1
        a[j] = value


def merge_sort(a):
    """Return a new ascending list by splitting and merging. Preserve input."""
    if len(a) < 2:
        return a[:]
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


def quick(a):
    """Return new ascending list using first pivot and three groups. Preserve input."""
    if len(a) < 2:
        return a[:]
    pivot = a[0]
    lower, equal, higher = [], [], []
    for x in a:
        if x < pivot:
            lower.append(x)
        elif x == pivot:
            equal.append(x)
        else:
            higher.append(x)
    return quick(lower) + equal + quick(higher)


class Buffer:
    """Fixed positive capacity, integers only. Use circular storage."""
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.front = 0
        self.size = 0

    def add(self, x):
        """Append at back. Return False if full, True on success."""
        if self.size == len(self.data):
            return False
        self.data[(self.front + self.size) % len(self.data)] = x
        self.size += 1
        return True

    def take(self, newest):
        """Remove and return newest for True (stack), oldest for False (queue), None if empty."""
        if self.size == 0:
            return None
        self.size -= 1
        if newest:
            index = (self.front + self.size) % len(self.data)
        else:
            index = self.front
            self.front = (self.front + 1) % len(self.data)
        x = self.data[index]
        self.data[index] = None
        return x


class Link:
    def __init__(self, value, following=None):
        self.value = value
        self.following = following


def prepend(head, value):
    """Return new Link before head (None for empty list)."""
    return Link(value, head)


def locate(head, key):
    """Return first matching Link or None."""
    while head is not None and head.value != key:
        head = head.following
    return head


def unlink(head, key):
    """Remove first matching link, reusing surviving nodes. Return resulting head."""
    if head is None:
        return None
    if head.value == key:
        return head.following
    prev = head
    while prev.following is not None:
        if prev.following.value == key:
            prev.following = prev.following.following
            break
        prev = prev.following
    return head


class Node:
    def __init__(self, value):
        self.value = value
        self.left = self.right = None


def insert(root, x):
    """Return binary search tree root after insertion. Ignore duplicates. None means empty."""
    if root is None:
        return Node(x)
    if x < root.value:
        root.left = insert(root.left, x)
    elif x > root.value:
        root.right = insert(root.right, x)
    return root


def remove(root, x):
    """Return updated search tree root. Replace two-child matches by right subtree minimum."""
    if root is None:
        return None
    if x < root.value:
        root.left = remove(root.left, x)
    elif x > root.value:
        root.right = remove(root.right, x)
    elif root.left is None:
        return root.right
    elif root.right is None:
        return root.left
    else:
        successor = root.right
        while successor.left is not None:
            successor = successor.left
        root.value = successor.value
        root.right = remove(root.right, successor.value)
    return root


def post(root):
    """Return left-right-root values as a list."""
    if root is None:
        return []
    return post(root.left) + post(root.right) + [root.value]


def breadth(root):
    """Return values level by level, left to right, as a list."""
    result = []
    waiting = deque()
    if root is not None:
        waiting.append(root)
    while waiting:
        node = waiting.popleft()
        result.append(node.value)
        if node.left is not None:
            waiting.append(node.left)
        if node.right is not None:
            waiting.append(node.right)
    return result


def estimate(x, y, goal_x, goal_y):
    """Grid with unit horizontal and vertical moves. Return Manhattan distance."""
    return abs(goal_x - x) + abs(goal_y - y)


def route(graph, start, goal, h):
    """Return (cost or None, settled names in order). Consistent h, alphabetical ties."""
    cost = {start: 0}
    waiting = {start}
    order = []
    while waiting:
        u = min(waiting, key=lambda v: (cost[v] + h[v], v))
        waiting.remove(u)
        order.append(u)
        if u == goal:
            return cost[u], order
        for v, weight in graph[u].items():
            candidate = cost[u] + weight
            if v not in cost or candidate < cost[v]:
                cost[v] = candidate
                waiting.add(v)
    return None, order
