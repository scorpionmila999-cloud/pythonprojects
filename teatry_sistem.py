STATE_START = 1
STATE_MAIN_MENU = 2
STATE_MOVIES_LIST = 3
STATE_BUY_TICKET = 4
STATE_SNACKS_MENU = 5
STATE_MY_TICKET = 6
STATE_EXIT = 0
ticket = 0
movies = [
 ["Человек-паук", "фантастика", 350],
 ["Холодное сердце", "мультфильм", 300],
 ["Интерстеллар", "фантастика", 400],
 ["Один дома", "комедия", 250]
] 
snacks = [
 ["Попкорн маленький", 180],
 ["Попкорн большой", 300],
 ["Кола", 150],
 ["Начос", 220]
]
global_current_state = STATE_START

def process_state_start():
    global global_current_state
    print("добро пожаловать в кинотеатр Панорама!")
    print("здесть вы можете посмотреть фильмы,купить билет и выбрать закуски!")
    input("Нажмите Enter, чтобы продолжить")
    


    global_current_state = STATE_MAIN_MENU

def process_state_main_manu():
    global global_current_state 
    print("Главное меню")
    print()
    print("1) Посмотреть фильмы")
    print("2) Купить билет")
    print("3) Посмотреть закуски и напитки")
    print("4) Посмотреть мой билет")
    print("0) Выйти из программы")

    choose = int(input("выберите действие"))

    if choose == 1:
        global_current_state = STATE_MOVIES_LIST
    elif choose == 2:
        global_current_state = STATE_BUY_TICKET
    elif choose == 3:
        global_current_state = STATE_SNACKS_MENU
    elif choose == 4:
        global_current_state = STATE_MY_TICKET
    elif choose == 0:
        global_current_state = STATE_EXIT

def process_state_movies_list():
    global global_current_state

    for i in range(4):
        for j in range(5):
            print(f" {movies[i][j]}", end="")

    input("Нажмите Enter, чтобы вернуться в главное меню")        
    global_current_state = STATE_MAIN_MENU

def process_state_buy_ticket():
    global global_current_state
    global global_ticket
    global ticket   
    for i in range(4):
        for j in range(5):
            print(f" {movies[i][j]}", end="")

    film = int(input("Введите номер фильма"))
    name = int("Введите свое имя: ")
    count = int(input("Введите кол-во билетов:"))
    if film == 1:
        cost = movies[0][2] * count
    elif film == 2:
        cost = movies[1][2] * count    
    elif film == 3:
        cost = movies[2][2] * count
    elif film == 4:
        cost = movies[3][2] * count
       
    global_ticket = [name, movies[film-1][0], count, cost]
    
    print("Билет куплен!")
    print()
    print(f"Зритель: {global_ticket[0]}")
    print(f"Фильм: {global_ticket[1]}")
    print(f"Количество билетов: {global_ticket[2]}")
    print(f"Итого: {global_ticket[3]} руб.")
    global_current_state = STATE_MAIN_MENU
    ticket += 1

def process_state_snacks_menu():
    global global_current_state
    print("Закуски и напитки")
    print()
    for i in range(4):
        for j in range(3):
            print(f" {snacks[i][j]}", end="")

        print()

    input("Нажмите Enter, чтобы вернуться в главное меню.")
    global_current_state = STATE_MAIN_MENU    
def process_state_my_ticket():
    global global_current_state
    global ticket
    global global_ticket 
    if ticket == 0:
        print("Вы пока не купили билет.")
    else:
        print("Билет куплен!")
        print()
        print(f"Зритель: {global_ticket[0]}")
        print(f"Фильм: {global_ticket[1]}")
        print(f"Количество билетов: {global_ticket[2]}")
        print(f"Итого: {global_ticket[3]} руб.")
        input("Нажмите Enter, чтобы вернуться в главное меню.")
        global_current_state = STATE_MAIN_MENU
def process_state_exit():
    print("Программа завершена.")

is_run = True 

while is_run == True:
    if global_current_state == STATE_START:
        process_state_start()
    elif global_current_state == STATE_MAIN_MENU:
        process_state_main_manu()
    elif global_current_state == STATE_MOVIES_LIST:
        process_state_movies_list()
    elif global_current_state == STATE_BUY_TICKET:
        process_state_buy_ticket()
    elif global_current_state == STATE_SNACKS_MENU:
        process_state_snacks_menu()
    elif global_current_state == STATE_MY_TICKET:
        process_state_my_ticket()
    elif global_current_state == STATE_EXIT:
        process_state_exit()
        is_run = False  

        #dkkdkodk    
