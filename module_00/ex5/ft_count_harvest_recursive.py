def ft_count_harvest_recursive(i: int = 1, days: int = -1):
    if days == -1:
        days = int(input("Days until harvest: "))
    if i <= days:
        print(f"Day {i}")
        ft_count_harvest_recursive(i + 1, days)
    elif i > days:
        print("Harvest time!")
