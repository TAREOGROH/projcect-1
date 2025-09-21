import random

rand_num = random.randint(1, 100)
print("Random number between 1 and 100:", rand_num)

rand_float = random.random()
print("Random float between 0 and 1:", rand_float)

colors = ["Red", "Blue", "Green", "Yellow", "Black"]
rand_color = random.choice(colors)
print("Random color chosen:", rand_color)

numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print("Shuffled list:", numbers)
