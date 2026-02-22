# my-agent

## utils.py

### `calculate_average(numbers)`

Returns the average of a list of numbers. Returns `0` if the list is empty.

**Parameters**
- `numbers` — a list of numeric values

**Returns** — `float` average, or `0` for an empty list

**Example**
```python
calculate_average([10, 20, 30])  # 20.0
calculate_average([])            # 0
```

---

### `get_user_name(user)`

Returns the uppercased `name` field from a user dict. Returns `None` if the dict is falsy, the `name` key is missing, or the name is an empty string.

**Parameters**
- `user` — a dict expected to have a `"name"` key

**Returns** — uppercased name string, or `None`

**Example**
```python
get_user_name({"name": "alice"})  # "ALICE"
get_user_name({"name": ""})       # None
get_user_name({})                 # None
get_user_name(None)               # None
```
