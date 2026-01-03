def ft_count_harvest_recursive(current=1, d=None):
    if d is None:
        d = int(input("Days until harvest:"))
    if current > d:
        print("Harvest time!")
        return
    print("Day", current)
    return ft_count_harvest_recursive(current + 1, d)
