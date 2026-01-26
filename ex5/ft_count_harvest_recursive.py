
def ft_count_harvest_recursive(day=1, target=None):
    if target is None:
        target = range(int(input("Days until harvest: ")))
    if day in target:
        print("Day", day)
        ft_count_harvest_recursive(day + 1, target)
    else:
        print("Day", day)
        print("Harvest time!")
