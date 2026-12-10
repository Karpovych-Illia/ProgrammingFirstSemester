
def call_twice(func):
    def settings():
        func()
        return func()
    return settings