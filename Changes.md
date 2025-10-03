# Changes

## Refactoring (Task 1)
- user_service.py
  - Added: `_get_user_age`, `async _get_client`, `_set_client_credit`, `_find_user_by_email`, `_serialize_user`, and `_deserialize_user`.

## Caching (Task 2 – first step)
- lru_cache.py
  - Implemented `LRUCache` with `item_limit`, `has`, `get`, `set`.
  - Added: `_touch`

Refactored and got all 16 pytests passing. 