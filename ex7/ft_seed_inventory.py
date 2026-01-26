
def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        print(str.title(seed_type), "seeds:", quantity, "packets available")
    elif unit == "grams":
        print(str.title(seed_type), "seeds:", quantity, "grams total")
    elif unit == "area":
        print(str.title(seed_type), "seeds: covers", quantity, "square meters")
    else:
        print("Unknown unit type")
