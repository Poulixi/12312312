import random

def get_random_number():
    min_value = int(input("Введіть найменше значення: "))
    max_value = int(input("Введіть найбільше значення: "))
    
    number = random.randint(min_value, max_value)
    return number

result = get_random_number()
print("Випадкове число з діапазону:", result)
