import random

random_list = [[random.randint(-100,100) for i in range(random.randint(3,5))]
               for j in range(random.randint(2,5)) ]
print('Сгенерированный список со вложенными списками: ', random_list)
min_el_index = [0, 0]
min_el = random_list[min_el_index[0]][min_el_index[1]]
for i in range(len(random_list)):
    if min(random_list[i]) < min_el:
        min_el = min(random_list[i])
        min_el_index = [i, random_list[i].index(min_el)]

print(f'Минимальный элемент списка: {min_el} и индекс его строки и позиции: {min_el_index}')
