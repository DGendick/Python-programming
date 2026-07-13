# users_data |0 - index |1 - Username |2 - Firstname |3 - Surname |4 - Date of birth |5 - Email |6 - Password |
import os
import getpass
import rating_and_feedback
import bcrypt

from datetime import datetime
user_auth_done = False
curr_user = []
def auth(user_auth_done, curr_user):
    vis_divider = '======================'      #разделитель для меню

    file_path = "users/users_data.csv"
    printer = []
    step = 999

    if not os.path.exists(file_path):   #Создаем файл если его нет
        if not os.path.exists("users"):
            os.mkdir("users")
        index = 0
        printer.append(0)
        username =  str("Admin")
        printer.append(username)
        firstname = str("Dmitrii")
        printer.append(firstname)
        surname = str("Gendik")
        printer.append(surname)
        dob = str("07-10-1996")
        dob = datetime.strptime(dob,"%d-%m-%Y")#(dob, "%Y-%m-%d)
        printer.append(str(dob.date()))
        email = str("dmitriigendik@yandеx.ru")
        printer.append(email)
        password = str(bcrypt.hashpw(b'0000',bcrypt.gensalt()))
        printer.append(password)
        
        with open(file_path,'w', encoding='utf-8') as file:
            file.write(f"{','.join(map(str, printer))}\n")
    while True:
        match step:
            case 0: 
                user_auth_done = False
                curr_user = []
                return user_auth_done, curr_user
            case 999: #Меню
                print(vis_divider)
                print("1. Регистрация")
                print("2. Аутентификация")
                if user_auth_done:
                    print("3. Просмотреть оставленные отзывы")
                print("0. Выход")
                print(vis_divider)
                step =  input('Введите интересующую вас операцию > ')
                try:
                    step =  int(step)
                except:
                    print(f"Ошибка! {step} - не является командой")
                    step = 999
            case 1: #Регистрация пользователя
                users_data = open(file_path).read().split("\n")
                users_data_t =[]
                for i in range(len(users_data)):
                    users_data_t.append(users_data[i].split(","))
                users_data = users_data_t
                index = len(users_data) - 1
                printer.append(index)
                print(vis_divider)
                print('Регистрация нового пользователя')
                print(vis_divider)
                while True:
                    username =  str(input('Введите логин > '))
                    i = 0
                    user_exist = False
                    for i in range(len(users_data)-1):
                        if users_data[i][1] == username:
                            user_exist = True
                    if user_exist:
                        print('Пользователь с таким логином уже существует. Попробуйте ввести другой\n')
                    else:
                        printer.append(username)
                        break

                firstname = str(input('Введите имя пользователя > ')).capitalize()
                printer.append(firstname)
                surname = str(input('Введите фамилию пользователя > ')).capitalize()
                printer.append(surname)
                while True:
                    dob = str(input('Введите дату рождения в формате ДД-ММ-ГГГГ > '))
                    try:
                        dob = datetime.strptime(dob,"%d-%m-%Y")#(dob, "%Y-%m-%d)
                        break
                    except:
                        print(f"Данные введены неверно. Убедитесь, что формат соответствует ДД-ММ-ГГГГ")
                printer.append(str(dob.date()))
                step = 999
                while True:
                    email = str(input('Введите email пользователя > '))
                    i = 0
                    email_exist = False
                    for i in range(len(users_data)-1):
                        if users_data[i][5] == email:
                            email_exist = True
                    if email_exist:
                        print('Пользователь с такам email уже существует. Попробуйте ввести другой\n')
                    else:
                        printer.append(email)
                        break
                while True:
                    password = str(getpass.getpass(prompt="Введите пароль пользователя >  ")) #str(input('Введите пароль пользователя > '))
                    password_confirm = str(getpass.getpass(prompt="Повторно введите пароль пользователя для подтверждения > "))
                    if password_confirm != password:
                        print('Пароли не совпадают. Пожалуйста повторите попытку\n')
                    else:
                        password = str(bcrypt.hashpw(password.encode("utf-8"),bcrypt.gensalt()))
                        printer.append(password)
                        break

                with open(file_path,'a', encoding='utf-8') as file:
                    file.write(f"{','.join(map(str, printer))}\n")

                print('Регистрация пройдена успешно\n')
            case 2: # Аутентификация пользователя
                if user_auth_done == True:
                        return user_auth_done, curr_user                            
                print(vis_divider)
                print('Аутентификация пользователя')
                print(vis_divider)
                while True:
                    printer = []
                    users_data = open(file_path).read().split("\n")
                    users_data_t =[]
                    for i in range(len(users_data)):
                        users_data_t.append(users_data[i].split(","))
                    users_data = users_data_t
                    username =  str(input('Введите логин > '))
                    printer.append(username)
                    password = str(getpass.getpass(prompt="Введите пароль пользователя >  "))
                    printer.append(password)
                    for i in range(len(users_data)-1):
                        if printer[0] == users_data[i][1]:
                            if bcrypt.checkpw(printer[1].encode("utf-8"),users_data[i][6][2:-1].encode("utf-8")):#printer[1] ==users_data[i][6]:

                                user_auth_done = True
                                
                                curr_user = [users_data[i][0],users_data[i][1]]
                                print(f"\nС возвращением, {curr_user[1]}!")
                                step = 999
                                return user_auth_done, curr_user
                                #break
                            else:
                                print(vis_divider)
                                print("Введен неверный пароль")
                                print(vis_divider)
                                print("1. Повторить попытку")
                                print("0. Вернуться в главное меню")

                                cmd = input("> ")

                                if cmd == "1":
                                    step_case_2 = 1
                                    break
                                elif cmd == "0":
                                    step_case_2 = 0
                                    break
                                else:
                                    print(f"Ошибка! {cmd} - не является командой")
                        else:
                            step_case_2 = 2
                    match step_case_2:
                        case 1:
                         ...
                        case 0:
                            break
                        case 2:
                            print(f"\nПользователь {printer[0]} не найден")
                            step = 999
                            break
            case 3:#удаление отзыва
                if user_auth_done:
                    rating_and_feedback.rating(0,curr_user,3)
                    step = 999
                else:
                    print("Для просмотра отзывов выполните аутентификацию")
                    step = 999
            case _:
                print(f"Ошибка! {step} - не является командой")
                step = 999
                            
if __name__ == '__main__':
    auth(False,[])
                               
                    
                            



