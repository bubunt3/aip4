nomer1 = int(input('Введи первый номер билета')) #Проверяет верхнее или нижнее место
nomer2 = int(input('Введи второй номер билета')) #Проверяет купе или боковое

if nomer1 % 2 == 0 and nomer2 % 2 == 0:
    print('Верхнее место в купе')

if nomer1 % 2 != 0 and nomer2 % 2 == 0:
    print('Нижнее место в купе')

if nomer1 % 2 == 0 and nomer2 % 2 != 0:
    print('Боковое место')
    
if nomer1 % 2 != 0 and nomer2 % 2 != 0:
    print('Боковое место')
    
