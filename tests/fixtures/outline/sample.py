"""Invented module for the outline tests."""
import functools


def greet(name):
    return "hello " + name


class Basket:
    def __init__(self):
        self.items = []

    @functools.lru_cache
    def total(self):
        return len(self.items)


async def fetch_all():
    return []
