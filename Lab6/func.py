from deco import call_twice

counter = 0


@call_twice
def myfunction():
    global counter
    counter += 1
    print("Виклик №", counter)
    return "Повернене значення - №" + str(counter)