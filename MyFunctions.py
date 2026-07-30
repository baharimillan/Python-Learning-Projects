import time

def Sum(x, y):
    return x + y


def InputNumber():
    return int(input("Enter a number:"))


def ai_print(text):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(0.03)
    print("")