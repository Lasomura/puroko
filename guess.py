def guess_game(secret, attempt):
    if attempt < secret:
        return "больше"
    elif attempt > secret:
        return "меньше"
    else:
        return "угадал"


print(guess_game(50, 30))
print(guess_game(50, 70))
print(guess_game(50, 50))
