total_money = 100
total_animals = 100

for bulls in range(11):
    for cows in range(21):
        calves = total_animals - bulls - cows
        cost = bulls * 10 + cows * 5 + calves * 0.5
        if cost == total_money:
                print(f"Быков:{bulls}, Коров: {cows}, Телят:{calves}")
