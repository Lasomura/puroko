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


# тесты, предложенные ии
def test_guess_game():
    # Базовые сценарии
    assert guess_game(50, 30) == "больше"
    assert guess_game(50, 70) == "меньше"
    assert guess_game(50, 50) == "угадал"

    # Граничные значения (±1)
    assert guess_game(10, 9) == "больше"
    assert guess_game(10, 11) == "меньше"

    # Нулевые и отрицательные значения
    assert guess_game(0, 0) == "угадал"
    assert guess_game(-5, -10) == "больше"
    assert guess_game(-5, -1) == "меньше"


if __name__ == "__main__":
    test_guess_game()
    print("Все тесты пройдены успешно!")
