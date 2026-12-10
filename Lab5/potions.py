from ingradiens import TYPES


EFFECTS = ["здоров'я", "сили", "швидкості", "невидимості", "мудрості",
           "удачі", "вогнестійкості", "нічного бачення", "підводного дихання",
           "регенерації"]

SIZES = ["Мале зілля", "Зілля", "Велике зілля", "Еліксир",
         "Великий еліксир"]


def create_potion_pool():  # функція, що створює список усіх 50 зілль
    pool = []
    try:
        for size_index in range(len(SIZES)):  # перебираємо номери розмірів: 0, 1, 2, 3, 4
            for effect_index in range(len(EFFECTS)):  # для кожного розміру перебираємо номери ефектів: 0...9
                potion = {
                    "name": SIZES[size_index] + " " + EFFECTS[effect_index],  # назва = розмір + ефект
                    "recipe": [TYPES[effect_index], TYPES[(effect_index + size_index) % len(TYPES)]],
                    # рецепт (% щоб не вийти за межі списку)
                    "price": 20 + size_index * 20 + effect_index * 2,
                }
                pool.append(potion)
    except Exception as e:
        print("Помилка створення пулу зілль:", e)
    return pool