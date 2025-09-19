import time
import sys

def typewritereffect(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.025)

def typewritereffectinput(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.025)
    value = input()
    return value
Yourname = typewritereffectinput("Please enter a text")
print(typewritereffect(Yourname))
