import random

random_list = [[random.randint(-100,100) for i in range(random.randint(3,5))]
               for j in range(random.randint(2,5)) ]
print('Сгенерированный список со вложенными списками: ', random_list)
sum_list = []
max_sum = sum(random_list[0])
for i in random_list:
    sum_list.append(sum(i))
    if sum(i) > max_sum:
        max_sum = sum(i)

print('Сумма каждого из подсписков:',*sum_list,f'\n Масимальная сумма подсписка {max_sum}\n'
                                               f'Сумма всех элементов списка: {sum(sum_list)}')
