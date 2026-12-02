import random

def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    elif level == 3:
        return random.randint(100, 999)
    else:
        raise ValueError
def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level not in [1, 2, 3]:
                raise ValueError
        except ValueError:
            pass
        else:
            return level

def ask(x, y):
    for _ in range(3):
        try:
            answer = int(input(f"{x} + {y} = "))
            if answer == x + y:
                return True
        except ValueError:
            pass
        print("EEE")
    print(f"{x} + {y} = {x + y}")
    return False
def main():
    level = get_level()
    score = 0
    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        if ask(x, y):
            score += 1
    print(f"Score: {score}")

if __name__ == "__main__":
    main()