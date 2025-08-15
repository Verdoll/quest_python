#квест
from random import randint

# основные переменные
life = 5
coins = 1
inspectables_Home = {
    'Shkaf':randint(0,1),
    'Bed':randint(0,1),
    'Tumba':randint(0,1)
}
text_RU_home ={
    'Shkaf' : 'Шкаф',
    'Bed' : 'Кровать',
    'Tumba' : 'Тумбочку',
    'Sword' : 'Меч',
    'Amulet' : 'Амулет'
}
dialogstates = {
    'Marry_street' : False,
    'Bomzh' : False,
    'Bomzh_get_coin' : False,
    'Bomzh_2' : False,
    'Trader' : False,
}

items = {
    'Sword' : False,
    'Amulet' : False,
    'Map_of_Forests' : False,
}

color_text ={
    'Red':'\033[31m',
    'Yellow' : '\033[93m',
    'Cyan' : '\033[36m',
    'Purple' : '\033[35m',
    'End' : '\033[0m'
}
def how_much_coins():
    global coins
    print(f"\033[93mУ вас {coins} монет\033[0m")

def how_much_life():
    global life
    print(f'\033[31mКоличество жизней: {life}\033[0m')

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


def dialog_with_Marry():
    if dialogstates['Marry_street'] == True:
        #добавить диалог после получения амулета
        #награда - сердечко (?)
        print('\033[35m О, это снова ты? Не находил моего амулета в лесу?(( \033[0m')
    if dialogstates['Marry_street'] == False:
        print('\033[35mЗдравствуй!\033[0m')
        print('\033[35mНе мог бы ты мне помочь?\n дело в том что я потеряла свой амулет где-то в лесу \n если принесешь его, получишь достойную награду <3\033[0m')
        print('Действия: \n 1. Согласиться   2. Отказаться')
        activity = input()
        if activity == '1':
            print('\033[35mОоо спасибо огромное! буду ждать тебя здесь <3\033[0m')
        if activity == '2':
            print('\033[35m Оу, поняла.Ну в любом случае, я буду пока здесь. Приходи если передумаешь( \033[0m')
        dialogstates['Marry_street'] = True


def story_of_city():
    print(f'''{color_text["Purple"]}Город Нексус - некогда вторая столица королевства. Отличался огромным количеством
ученых и исследователей, живших тут. Но, сейчас, как ты можешь видеть, не то что ученых - обычных жителей то не найти 
все это из-за событий, произошедших не так давно. Если говорить в кратце, Король Римур IV отдал приказ о...
Скажем так, "коммандировке" для всех важных для страны людей в столицу..
В общем, из-за диверсии со стороны Северного Королевства, почти все важные шишки погибли. Ну а король...
В общем, жителям это тоже очень не понравилось и началась массовая эмиграция в соседние государства.
Но, увы, даже там люди не нашли спокойной жизни.. Тааак, что-то я отошел от темы, да? Вернемся к городу. Так вот,
Город был построен еще в 206 году от Конца Великой Войны по приказу короля Римура I. Тогда он был центром для науки.
Огромное количество известных людей именно отсюда. Спустя 30 лет его уже именовали Второй Столицей. Места здесь тоже
довольно живописные - тут тебе и лес для всевозможных исследований тех времен, и некогда величественный собор Трех Ангелов,
и даже подземная часть города.. Правда вход туда завалило пару дней назад. Но думаю скоро он снова откроется.
Главное будь осторожен, опасности тут на каждом шагу, хотя все и кажутся спокойными - это лишь чтобы не привлекать ничье внимание..
Нуу наверное все. Ты прости, за это время я уже забыл все что рассказывал раньше. а теперь можешь идти, мне нужно потратить сей заработок)
{color_text["End"]}''')


def dialog_with_Bomzh():
    global coins
    if dialogstates['Bomzh'] == True and dialogstates['Bomzh_get_coin'] == False:
        print('Вернулся дать мне монетку?')
        print('Действия: \n1.Дать монету    2. Не давать')
        activity = input()
        if activity == '1' and coins >= 1:
            print(f'{color_text["Yellow"]}Вы отдали монету{color_text["End"]}')
            print('Ух ты, я уж думал не дождусь. Ну слушай!')
            dialogstates['Bomzh_get_coin'] = True
            coins -=1
            story_of_city()
        else:
            print('Серьезно?')
    elif dialogstates['Bomzh'] == False and dialogstates['Bomzh_get_coin'] == False:
        print("Вы подходите к бродяге")
        print('''   - Чего смотришь?
        Когда-то и я ходил тут с улыбкой на лице и был таким же наивным как ты..
        Да уж, а ведь еще пару лет назад я ходил тут и рассказывал всем о городе
        Но увы, экскурсии ныне не популярны..
        Хотя ты выглядишь новеньким тут. Хочешь расскажу о местных землях за пару грошей? Всего одну монетку..''')
        print(f'Действия: \n {color_text["Yellow"]} 1. Отдать 1 монету{color_text["End"]}     2. Не давать ничего :(')
        activity = input()
        if activity == '1' and coins >= 1:
            print('Спасибо, не представляешь какая это для меня радость, снова получить деньги за этот заезжанный рассказ о городе')
            print(f'{color_text["Yellow"]}ВЫ ОТДАЛИ ОДНУ МОНЕТУ БРОДЯГЕ{color_text["End"]}')
            coins -= 1
            dialogstates['Bomzh_get_coin'] = True
            dialogstates['Bomzh'] = True
            story_of_city()
        elif activity == '1' and coins <= 0:
            print(f'{color_text["Yellow"]}НЕДОСТАТОЧНО СРЕДСТВ ((({color_text["End"]}')
            dialogstates['Bomzh'] = True
            print('Совсем нет денег? Ладно, могу и так рассказать если хочешь.. Все равно делать нечего..(')
            story_of_city()
            dialogstates['Bomzh_get_coin'] = True
        elif activity == '2':
            print('     -Ой, ну не очень то и хотелось. Жмот ты, знаешь об этом?')
            dialogstates['Bomzh'] = True
    elif dialogstates['Bomzh'] == True and dialogstates['Bomzh_get_coin'] == True and dialogstates['Bomzh_2'] == False:
        print('Увы, мне больше нечего рассказать тебе, а деньги за тот же самый рассказ брать с тебя было бы странно')
        dialogstates['Bomzh_2'] = True
    elif dialogstates['Bomzh'] == True and dialogstates['Bomzh_get_coin'] == True and dialogstates['Bomzh_2'] == True:
        print('Снова ты?\nВидел тут недавно странную девицу. Ищет какой-то амулет...\n Но скажу по секрету, какая-то она странная, правда. Я бы ей не доверял..')


def trader_dialog():
    print('Хочешь спросить о чем-нибудь?')
    print(f'{color_text["Cyan"]}подсказка: изучайте мир, чтобы открывать новые диалоги (пропущенные цифры - пропущенные диалоги или активности)*{color_text["End"]}')
    first_message = 'Спросить:\n 1.как продвигается торговля?'
    question_about_Marry = '\n2. Девушка возле моего дома..'
    question_about_bomzh = '\n3. Тот бродяга на улице...'

    exit_dialog = '\n 4. Прервать диалог'
    if dialogstates['Marry_street'] == True:
        first_message += question_about_Marry
    if dialogstates['Bomzh'] == True:
        first_message += question_about_bomzh
    first_message += exit_dialog
    print(first_message)
    activity = input()
    while activity != '4':
        if activity == '1':
            print('Не очень, как видишь. Жителей почти не осталось. Но с другой стороны и товара то у меня не то чтобы много..')
        elif activity == '2':
            print('Оу, тоже видел ее.странная девица, мне даже на секунду показалось что ее глаза были какого-то странного оттенка когда она только зашла ко мне'
                  'Но на самом деле жалко бедняжку. Ходит тут с просьбами об каком-то амулете и места себе не находит')
        elif activity == '3':
            print('Ты про того горе-экскурсовода? Ха он вечно всем твердил что его профессия будет процветать вечно) Ну и кто теперь в праве смеяться?')
        else:
            print("Что прости?")
        print(first_message)
        activity = input()
    print('Действия: \n 1.посмотреть товары   2.Разговор    3. Выйти из магазина')


def city_shop_buy():
    global coins
    global items
    sword_txt = f'\n1. Меч - {color_text["Yellow"]} 5 монет {color_text["End"]}'
    map_txt = f'\n2. Карта леса - {color_text["Yellow"]} 10 монет {color_text["End"]}'

    first_message = f'Выберете вещь c ее порядковым номером для покупки при помощи соответствующей цифры:'
    if items['Sword'] == False:
        first_message = first_message + sword_txt
    if items['Map_of_Forests'] == False:
        first_message = first_message + map_txt
    print(first_message)

    #ДОБАВИТЬ ЕЩЕ ПРЕДМЕТОВ!!
    activity = input()
    if activity == '1' and items['Sword'] == False:
        if coins >= 5:
            print(f'{color_text["Yellow"]} вы потратили 5 монет и получили {text_RU_home["Sword"]}{color_text["End"]}')
            coins -= 5
            items['Sword'] = True
        else:
            print('Недостаточно монет :(')
            print('Действия: \n 1.посмотреть товары   2.Разговор    3. Выйти из магазина')
    elif activity == '2' and items['Map_of_Forests'] == False:
        if coins >= 10:
            print(f'{color_text["Yellow"]} вы получаете карту леса !{color_text["End"]}')
            coins -= 10
            items['Map_of_Forests'] = True
        else:
            print('Недостаточно монет для покупки')
            print('Действия: \n 1.посмотреть товары   2.Разговор    3. Выйти из магазина')
    else:
        print('Прости, но прилавок с этим номером пуст (')
        print('Действия: \n 1.посмотреть товары   2.Разговор    3. Выйти из магазина')


def city_shop():
    if dialogstates['Trader'] == False:
        print('О, нечасто здесь увидишь новые лица!')
    print('Добро пожаловать в мою лавку. Хочешь купить что-нибудь?')
    print('Действия: \n 1.посмотреть товары   2.Разговор    3. Выйти из магазина')
    activity = 'Надо добавить инфу за деньги тут. Ибо монетки надо тоже добавлять будет почаще для интереса'
    activity = input()
    while activity != '3':
        if activity == '1':
            city_shop_buy()
        if activity == '2':
            trader_dialog()
        activity = input()







def main_street():
    print(f"{color_text['Cyan']} Вы вышли на центральную площадь {color_text['End']}")
    activity = 0
    while activity != '3':
        print('\nДействия: \n 1. Поговорить с бродягой  2. Зайти в магазин  3. Вернуться к дому')
        activity = input()
        if activity == '1':
            dialog_with_Bomzh()
            print(f'\n{color_text["Cyan"]}Вы снова на центральной площади{color_text["End"]}')
        elif activity == '2':
            city_shop()


def street():
    how_much_life()
    how_much_coins()
    activity = 'hello reader!!!'
    while activity != '3':
        print("Действия:\n 1.Поговорить с девушкой  2. Пойти на площадь  3. Пойти в церковь(не готово)")
        activity = input()
        if activity == '1':
            dialog_with_Marry()
        elif activity == '2':
            main_street()

#Основной цикл
while life != 0:
    start()
    home()
    print(f"\033[36m Вы вышли на улицу. Удачи!\033[0m")
    print('Вы видите возле вашего дома незнакомую девушку, что будете делать?')
    street()
    break

