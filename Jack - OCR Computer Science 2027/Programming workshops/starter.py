"""Illustrative Python 3. Work on small inputs."""
from collections import deque


def count_open(times, limit):
    """Count non-negative times at most limit. Negative means closed."""
    raise NotImplementedError


def steps(n):
    """Recursively sum integers from 1 through n, n >= 0."""
    raise NotImplementedError


class Pass:
    """Base pass with a fixed extra cost."""
    def __init__(self, fee):
        self._fee = fee

    def cost(self, minutes):
        return minutes + self._fee


class ReturnPass(Pass):
    def cost(self, minutes):
        """Charge for twice the minutes but just one fee. Reuse Pass.cost."""
        raise NotImplementedError


def pick(weights, target):
    """Positive integers. Return first exact subset as list, include first then skip, or None."""
    raise NotImplementedError


def linear(a, key):
    """Scan left to right. Return first index or -1."""
    raise NotImplementedError


def binary(a, key):
    """Ascending distinct numbers. Halve the interval. Return index or -1."""
    raise NotImplementedError


def bubble(a):
    """Sort ascending in place, stopping after a swap-free pass. Return None."""
    raise NotImplementedError


def insertion(a):
    """Sort ascending in place by inserting into a sorted prefix. Return None."""
    raise NotImplementedError


def merge_sort(a):
    """Return a new ascending list by splitting and merging. Preserve input."""
    raise NotImplementedError


def quick(a):
    """Return new ascending list using first pivot and three groups. Preserve input."""
    raise NotImplementedError


class Buffer:
    """Fixed positive capacity, integers only. Use circular storage."""
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.front = 0
        self.size = 0

    def add(self, x):
        """Append at back. Return False if full, True on success."""
        raise NotImplementedError

    def take(self, newest):
        """Remove and return newest for True (stack), oldest for False (queue), None if empty."""
        raise NotImplementedError


class Link:
    def __init__(self, value, following=None):
        self.value = value
        self.following = following


def prepend(head, value):
    """Return new Link before head (None for empty list)."""
    raise NotImplementedError


def locate(head, key):
    """Return first matching Link or None."""
    raise NotImplementedError


def unlink(head, key):
    """Remove first matching link, reusing surviving nodes. Return resulting head."""
    raise NotImplementedError


class Node:
    def __init__(self, value):
        self.value = value
        self.left = self.right = None


def insert(root, x):
    """Return binary search tree root after insertion. Ignore duplicates. None means empty."""
    raise NotImplementedError


def remove(root, x):
    """Return updated search tree root. Replace two-child matches by right subtree minimum."""
    raise NotImplementedError


def post(root):
    """Return left-right-root values as a list."""
    raise NotImplementedError


def breadth(root):
    """Return values level by level, left to right, as a list."""
    raise NotImplementedError


def estimate(x, y, goal_x, goal_y):
    """Grid with unit horizontal and vertical moves. Return Manhattan distance."""
    raise NotImplementedError


def route(graph, start, goal, h):
    """Return (cost or None, settled names in order). Consistent h, alphabetical ties."""
    raise NotImplementedError
