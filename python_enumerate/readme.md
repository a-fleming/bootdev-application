# Enumerate

No-index loops are great when we only need the item in a list:

```py
objectives = ["Slay the dragon", "Find the lost key", "Escape the cave"]

for objective in objectives:
    print(objective)

# Prints:
# Slay the dragon
# Find the lost key
# Escape the cave
```

But sometimes we need the item *and* its index. Python's `enumerate()` function gives us both:

```py
objectives = ["Slay the dragon", "Find the lost key", "Escape the cave"]

for i, objective in enumerate(objectives):
    print(i, objective)

# Prints:
# 0 Slay the dragon
# 1 Find the lost key
# 2 Escape the cave
```

`i` is the index, and `objective` is the value at that index. `enumerate()` starts counting at `0`, just like normal list indexes.

<details open>
<summary>
<h2>Assignment</h2>
</summary>

Fantasy Quest needs to display each item in a player's inventory with its slot number.

Complete the `get_inventory_slots` function. It takes a list of strings named `items` and returns a new list of strings.

Each string in the returned list should use this format:

```py
"0: Healing Potion"
```

Here's an example of how your function should work:

```py
slots = get_inventory_slots(["Healing Potion", "Iron Sword"])
print(slots)
# ["0: Healing Potion", "1: Iron Sword"]
```

- [ ] Create an empty list to hold the slot strings.
- [ ] Use `enumerate()` to loop over each index and item in `items`.
- [ ] For each item, build a string with the index, a colon and space, then the item name.
- [ ] Return the new list.

</details>
