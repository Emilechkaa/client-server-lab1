import random 
numbers = [random.randint(1,100) for _ in range(10)]
print("Сгенерированный массив:", numbers)

max_num = numbers[0]
for num in numbers:
  if num > max_num:
    max_num = num
print("Наибольшее число в массиве:", max_num)
