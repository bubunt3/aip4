red = 'красный'
blue = 'синий'
yellow = 'желтый'

a = input('Введи первый цвет')
b = input('Введи второй цвет')
if ((red in a) or (red in b)) and ((blue in a) or (blue in b)):
    print('получился фиолетовый')

if ((red in a) or (red in b)) and ((yellow in a) or (yellow in b)):
    print('получился оранжевый')

if ((blue in a) or (blue in b)) and ((yellow in a) or (yellow in b)):
    print('получился зелёный')
