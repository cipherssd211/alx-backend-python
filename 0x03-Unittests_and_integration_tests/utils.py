#!/usr/bin/env python3
"""Utility functions for nested map access, HTTP JSON fetching,
and memoization."""
from typing import Mapping, Sequence, Any, Callable
import requests


def access_nested_map(nested_map: Mapping, path: Sequence) -> Any:
    """Access a value in a nested map using a sequence of keys."""
    current = nested_map
    for key in path:
        current = current[key]
    return current


def get_json(url: str) -> Mapping:
    """Fetch JSON content from a given URL."""
    response = requests.get(url)
    return response.json()


def memoize(method: Callable) -> Callable:
    """Decorator to memoize method results."""
    attr_name = "_memoized_" + method.__name__

    def wrapper(self):
        if not hasattr(self, attr_name):
            setattr(self, attr_name, method(self))
        return getattr(self, attr_name)

    return wrapper
