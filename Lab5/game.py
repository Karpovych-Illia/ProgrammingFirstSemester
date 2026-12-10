import config
from ingradiens import random_ingredient
from inventory import (add_item, remove_item, count_type, remove_by_type,
                       can_add, count_item, print_inventory)


def new_game(ingredient_pool):  # створює нову гру і повертає її стан
    state = {"gold": config.START_GOLD, "day": 1, "ingredients": [], "potions": []}
    try:
        give_daily_ingredients(state, ingredient_pool)
    except Exception as e:
        print("Помилка створення гри:", e)
    return state


def give_daily_ingredients(state, ingredient_pool):  # видає щоденні інгредієнти
    try:
        print("Ти знайшов нові інгредієнти:")
        for _ in range(config.DAILY_INGREDIENTS):
            name = random_ingredient(ingredient_pool)
            left = add_item(state["ingredients"], name, 1,
                            config.INGREDIENT_SLOTS, config.INGREDIENT_STACK)
            if left == 0:
                print("  + " + name)
            else:
                print("  (немає місця, " + name + " викинуто)")
    except Exception as e:
        print("Помилка видачі інгредієнтів:", e)


def show_status(state):  # показує день, золото та інвентарі
    try:
        print("\n=== День " + str(state["day"]) + "/" + str(config.MAX_DAYS) +
              " | Золото: " + str(state["gold"]) + "/" + str(config.GOAL_GOLD) + " ===")
        print_inventory(state["ingredients"], "Інгредієнти", config.INGREDIENT_SLOTS)
        print_inventory(state["potions"], "Зілля", config.POTION_SLOTS)
    except Exception as e:
        print("Помилка показу статусу:", e)


def show_recipes(potion_pool):  # показує список усіх зілль з рецептами
    try:
        print("--- Рецепти (потрібні типи інгредієнтів) ---")
        for i in range(len(potion_pool)):
            p = potion_pool[i]
            print(str(i + 1) + ". " + p["name"] + " | " + p["recipe"][0] + " + " +
                  p["recipe"][1] + " | ціна: " + str(p["price"]))
    except Exception as e:
        print("Помилка показу рецептів:", e)


def craft_potion(state, potion_pool):  # варіння зілля
    try:
        show_recipes(potion_pool)
        choice = int(input("Номер зілля (0 - назад): "))
        if choice == 0:
            return
        if choice < 1 or choice > len(potion_pool):
            print("Немає такого зілля!")
            return
        potion = potion_pool[choice - 1]

        need = {}  # словник: який тип інгредієнта і скільки штук треба
        for t in potion["recipe"]:
            if t in need:
                need[t] += 1
            else:
                need[t] = 1

        for t in need:  # перебираємо всі потрібні типи
            if count_type(state["ingredients"], t) < need[t]:  # якщо в інвентарі менше, ніж треба
                print("Не вистачає: " + t + " (треба " + str(need[t]) + ")")
                return

        if not can_add(state["potions"], potion["name"], config.POTION_SLOTS, config.POTION_STACK):  # якщо в інвентарі зілль немає місця
            print("Інвентар зілль повний! Продай зілля.")
            return

        for t in potion["recipe"]:  # перебираємо типи з рецепта
            remove_by_type(state["ingredients"], t)
        add_item(state["potions"], potion["name"], 1, config.POTION_SLOTS, config.POTION_STACK)  # додаємо зварене зілля в інвентар зілль
        print("Ти зварив: " + potion["name"] + "!")
    except ValueError:  # якщо гравець ввів не число (int() видає ValueError)
        print("Треба ввести число!")
    except Exception as e:  # будь-яка інша помилка
        print("Помилка варіння:", e)


def sell_potions(state, potion_pool):  # продає всі зілля
    try:
        prices = {}
        for p in potion_pool:
            prices[p["name"]] = p["price"]  # записуємо ціну під назвою зілля

        earned = 0
        while len(state["potions"]) > 0:  # поки в інвентарі зілль є хоч один слот
            slot = state["potions"].pop(0)  # забираємо перший слот зі списку через pop
            earned += prices[slot["name"]] * slot["count"]  # додаємо до заробітку: ціна помножена на кількість
        state["gold"] += earned  # додаємо заробіток до золота гравця
        print("Продано зілля на " + str(earned) + " золота.")
    except Exception as e:
        print("Помилка продажу:", e)


def check_ending(state):  # перевіряє, чи гра закінчилась: повертає "win", "lose" або None
    try:
        if state["gold"] >= config.GOAL_GOLD:
            return "win"
        if state["day"] > config.MAX_DAYS:
            return "lose"
        return None
    except Exception as e:
        print("Помилка перевірки кінця:", e)
        return None


def end_day(state, potion_pool, ingredient_pool):  # завершення дня: продаж, оренда, новий день
    try:
        print("\n--- Кінець дня " + str(state["day"]) + " ---")
        answer = input("Продати всі зілля? (y/n): ").lower()
        if answer == "y":
            sell_potions(state, potion_pool)
        elif answer == "n":
            print("Зілля залишаються в інвентарі.")
        else:
            print("Не зрозумів, зілля не продаю.")

        if check_ending(state) == "win":
            return "win"

        if state["gold"] < config.RENT:
            print("Не вистачило золота на оренду лабораторії...")
            return "lose"
        state["gold"] -= config.RENT
        print("Сплачено оренду: " + str(config.RENT) + " золота.")

        state["day"] += 1
        if check_ending(state) == "lose":
            return "lose"

        give_daily_ingredients(state, ingredient_pool)  # даємо нові інгредієнти на новий день
        return None
    except Exception as e:
        print("Помилка завершення дня:", e)
        return None


def show_ending(result, state):  # показує текст кінцівки
    try:
        if result == "win":
            print("\n*** ПЕРЕМОГА! ***")
            print("Ти назбирав " + str(state["gold"]) + " золота за " + str(state["day"]) +  # скільки золота і днів
                  " днів і купив найкращу лабораторію в місті. Ти став Великим Алхіміком!")
        elif result == "lose":
            print("\n*** ПОРАЗКА ***")
            print("Золота не вистачило: " + str(state["gold"]) + "/" + str(config.GOAL_GOLD) +  # скільки золота з цілі
                  ". Лабораторію забрали за борги, а ти пішов збирати трави в лісі...")
    except Exception as e:
        print("Помилка показу кінцівки:", e)


def game_loop(ingredient_pool, potion_pool):  # головний цикл гри
    state = new_game(ingredient_pool)  # створюємо нову гру
    result = None
    while result is None:
        try:
            show_status(state)  # показуємо день, золото та інвентарі
            print("\n1 - Рецепти | 2 - Зварити зілля | 3 - Закінчити день | 0 - Вийти")
            choice = input("> ")
            if choice == "1":
                show_recipes(potion_pool)  # показуємо рецепти
            elif choice == "2":
                craft_potion(state, potion_pool)  # варимо зілля
            elif choice == "3":
                result = end_day(state, potion_pool, ingredient_pool)  # завершуємо день, зберігаємо результат (win/lose/None)
            elif choice == "0":
                print("Вихід з гри.")
                return
            else:
                print("Невірна команда!")
        except Exception as e:
            print("Помилка в головному циклі:", e)
    show_ending(result, state)  # коли цикл закінчився - показуємо кінцівку