# helloworld.py
from datetime import datetime

hour = datetime.now().hour

if hour < 12:
    print("Good morning! Hello, world!")
elif hour < 18:
    print("Good afternoon! Hello, world!")
else:
    print("Good evening! Hello, world!")
