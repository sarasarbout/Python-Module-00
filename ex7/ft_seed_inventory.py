def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    d = seed_type.capitalize()
    if unit == "packets":
        print(d, "seeds:", quantity, unit, "available")
    elif unit == "grams":
        print(d, "seeds:", quantity, unit, "total")
    elif unit == "area":
        print(d, "seeds:", "covers", quantity, "square meters")
    else:
        print(d, "seeds:", quantity, "Unknown unit type")
