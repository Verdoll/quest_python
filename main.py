#квест
from random import randint
# основные переменные
life = 5
coins = 0
inspectables_Home = {
    'Shkaf':randint(0,1),
    'Bed':randint(0,1),
    'Tumba':randint(0,1)
}
text_RU_home ={
    'Shkaf' : 'Шкаф',
    'Bed' : 'Кровать',
    'Tumba' : 'Тумбочку'
}

def how_much_coins():
    global coins
    print(f"\033[93mУ вас {coins} монет\033[0m")


def player_got(thing, coin_bool):
    if coin_bool:
        print(f"вы обыскали {text_RU_home[thing]} и нашли монету! :)")
        global coins
        global inspectables_Home
        coins+=1
        inspectables_Home[thing] = 0
        how_much_coins()
    else:
        print(f'Вы обыскали {text_RU_home[thing]} и ничего не нашли :(')


def start():
    print("Вы играете в текстовый квест, чтобы выбирать варианты действий используйте цифры \n нажмите 1 для продолжения")
    start_num_for_game = 0
    while start_num_for_game != '1':
        start_num_for_game = input()

def inspect_home(x):
    if x == '2':
        player_got('Shkaf', inspectables_Home['Shkaf'])
    elif x == '3':
        player_got('Tumba', inspectables_Home['Tumba'])
    elif x == '4':
        player_got('Bed', inspectables_Home['Bed'])
    elif x == "1":
        pass
    else:
        print("Вы можете выбирать лишь между 1-4 вариантами")




def home():
    print('Вы находитесь Дома')
    print('Действия:\n 1. выйти на улицу    2.осмотреть шкаф    3.осмотреть тумбу   4.осмотреть кровать')
    activity = 0
    while activity != '1':
        activity = input()
        inspect_home(activity)



#Основной цикл
while life != 0:
    start()
    home()
    break

