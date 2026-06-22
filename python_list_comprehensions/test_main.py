from main import get_enchanted_items

run_cases = [
    (
        ["Magic Sword", "Iron Helmet", "Magic Wand"],
        ["Enchanted Magic Sword", "Enchanted Magic Wand"],
    ),
    (
        ["Leather Armor", "Steel Axe", "Magic Ring", "Magic Cloak"],
        ["Enchanted Magic Ring", "Enchanted Magic Cloak"],
    ),
]

submit_cases = run_cases + [
    ([], []),
    (["Rusty Dagger", "Wooden Shield"], []),
    (["Magic Staff"], ["Enchanted Magic Staff"]),
    (
        ["Magic Boots", "Magic Gloves", "Magic Hat"],
        ["Enchanted Magic Boots", "Enchanted Magic Gloves", "Enchanted Magic Hat"],
    ),
    (
        ["Anti-Magic Shield", "Cloth Robe", "Greater Magic Staff"],
        ["Enchanted Anti-Magic Shield", "Enchanted Greater Magic Staff"],
    ),
]


def test(input1, expected_output):
    print("---------------------------------")
    print(f"Inputs: {input1}")
    result = get_enchanted_items(input1)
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
