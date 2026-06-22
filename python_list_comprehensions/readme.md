# List Comprehensions

We've written a lot of loops that create new lists. They usually look something like this:

```py
fruits = ["apple", "cherry", "blueberry"]
pies = []

for fruit in fruits:
    pies.append(f"{fruit} pie")

print(pies)
# Prints: ["apple pie", "cherry pie", "blueberry pie"]
```

Python has a shorter way to write that same pattern. It's called a list comprehension:

```py
new_list = [new_value for value in old_list]
```

The `new_value` before the `for` is what gets added to the new list. It can be a modified version of the original value, or the original value unchanged. The `for value in old_list` part loops over the original list.

<details open>
<summary>
<h2>Transforming Items</h2>
</summary>

Here's the pie example rewritten as a list comprehension:

```py
fruits = ["apple", "cherry", "blueberry"]

pies = [f"{fruit} pie" for fruit in fruits]

print(pies)
# Prints: ["apple pie", "cherry pie", "blueberry pie"]
```

Each `fruit` becomes `f"{fruit} pie"` and gets added to the new list.

</details>

<details open>
<summary>
<h2>Filtering Items</h2>
</summary>

A list comprehension can also skip items. Add an `if` at the end and only items where the condition is `True` get included.

```py
scores = [55, 70, 85, 40, 90]

passing_scores = [score for score in scores if score >= 70]

print(passing_scores)
# Prints: [70, 85, 90]
```

We can transform and filter in the same list comprehension:

```py
names = ["anna", "bob", "alex", "sam"]

upper_a_names = [name.upper() for name in names if name[0] == "a"]

print(upper_a_names)
# Prints: ["ANNA", "ALEX"]
```

</details>

<details open>
<summary>
<h2>Assignment</h2>
</summary>

Fantasy Quest's enchanter only works on gear with `Magic` in its name.

Complete the `get_enchanted_items` function. It takes a list of strings named `items` and returns a new list of strings.

The returned list should contain only items where `"Magic" in item` is `True`. Each returned item should have `"Enchanted "` added to the front.

For example:

```py
items = ["Magic Sword", "Iron Helmet", "Magic Wand"]

get_enchanted_items(items)
# Returns: ["Enchanted Magic Sword", "Enchanted Magic Wand"]
```

Use a list comprehension to filter for items containing `"Magic"` and prepend `"Enchanted "` to each one.

</details>

<details>
<summary>
<h2>Tip</h2>
</summary>

Remember the order: first write the value to add, then the `for`, then the optional `if`.

```py
[new_value for item in items if condition]
```

</details>
