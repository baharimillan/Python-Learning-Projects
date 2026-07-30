import time

text = "Hello! I'm ChatGPT."

for ch in text:
    print(ch, end="", flush=True)
    time.sleep(0.03)

print()