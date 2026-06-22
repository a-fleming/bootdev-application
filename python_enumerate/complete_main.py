def get_inventory_slots(items):
    slots = []

    for i, item in enumerate(items):
        slots.append(f"{i}: {item}")

    return slots