import random

def random_color():
    return "#{:06x}".format(random.randint(0, 0xFFFFFF))

print("🎨 Your random hex color:", random_color())
