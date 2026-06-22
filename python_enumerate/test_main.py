from main import get_inventory_slots

run_cases = [
    (
        ["Healing Potion", "Iron Sword", "Leather Boots"],
        ["0: Healing Potion", "1: Iron Sword", "2: Leather Boots"],
    ),
    (
        ["Shortbow", "Arrow", "Torch", "Rope"],
        ["0: Shortbow", "1: Arrow", "2: Torch", "3: Rope"],
    ),
]

submit_cases = run_cases + [
    ([], []),
    (["Magic Wand"], ["0: Magic Wand"]),
    (
        ["Health Potion", "Mana Potion", "Stamina Potion"],
        ["0: Health Potion", "1: Mana Potion", "2: Stamina Potion"],
    ),
    (
        ["Rusty Dagger", "Cloth Robe", "Iron Buckler", "Cooked Fish", "Silver Key"],
        [
            "0: Rusty Dagger",
            "1: Cloth Robe",
            "2: Iron Buckler",
            "3: Cooked Fish",
            "4: Silver Key",
        ],
    ),
]


def test(input1, expected_output):
    print("---------------------------------")
    print(f"Inputs: {input1}")
    result = get_inventory_slots(input1)
    print(f"Expected: {expected_output}")
    print(f"Actual:   {result}")
    if result == expected_output:
        print("Pass")
        return True
    print("Fail")
    return False


def main():
    passed = 0
    failed = 0
    skipped = len(submit_cases) - len(test_cases)
    for test_case in test_cases:
        correct = test(*test_case)
        if correct:
            passed += 1
        else:
            failed += 1
    if failed == 0:
        print("============= PASS ==============")
    else:
        print("============= FAIL ==============")
    if skipped > 0:
        print(f"{passed} passed, {failed} failed, {skipped} skipped")
    else:
        print(f"{passed} passed, {failed} failed")


test_cases = submit_cases
if "__RUN__" in globals():
    test_cases = run_cases

main()
