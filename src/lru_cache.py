#!/usr/bin/env python3
from typing import Any, Optional
from collections import OrderedDict


class LRUCache:
    """
    A Least Recently Used (LRU) cache keeps items in the cache until it reaches its size
    and/or item limit (only item in our case). In which case, it removes an item that was accessed
    least recently.
    An item is considered accessed whenever `has`, `get`, or `set` is called with its key.

    Implement the LRU cache here and use the unit tests to check your implementation.
    """

    def __init__(self, item_limit: int):
        self._limit = int(item_limit)
        self._store: OrderedDict[str, Any] = OrderedDict()

    def _touch(self, key: str) -> None:
        if key in self._store:
            self._store.move_to_end(key, last=True)

    def has(self, key: str) -> bool:
        exists = key in self._store
        if exists:
            self._touch(key)
        return exists

    def get(self, key: str) -> Optional[Any]:
        if key not in self._store:
            return None
        self._touch(key)
        return self._store[key]

    def set(self, key: str, value: Any):
        if key in self._store:
            self._store[key] = value
            self._touch(key)
        else:
            self._store[key] = value
            self._touch(key)
            if self._limit > 0 and len(self._store) > self._limit:
                self._store.popitem(last=False)