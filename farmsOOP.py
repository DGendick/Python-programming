
import csv_util
import authenticationOOP
import math
import rating_and_feedback
import zip_util

class ZipCode:
    def __init__(self, zip_codes):
        self.zip_code = zip_codes[0]
        self.latitude =  zip_codes[1]
        self.longitude =  zip_codes[2]
        self.city =  zip_codes[3]
        self.state =  zip_codes[4]
        self.county =  zip_codes[5]

    def __str__(self):
        return f"{self.zip_code} - {self.city}, {self.state}"

    def get_coordinates(self):
        return self.latitude, self.longitude     

zip_codes = zip_util.read_zip_all("zip_codes_states.csv")
#farm_data, header = csv_util.read_csv("export.csv")
farm_data, header = csv_util.read_csv_oop("export.csv")
vis_divider = '======================'      #разделитель для меню
user_auth_done = False 
curr_user = []
zip_list = []
for row in zip_codes:
    zip_list.append(ZipCode(row))
    
def search_in_radius(lon1, lat1, lon2, lat2):
    EARTH_RADIUS_MILES = 3958.8
    if lat1 is None or lat2 is None or lon1 is None or lon2 is None:
        c = 10000
        return c
    lon1, lat1, lon2, lat2 = map(math.radians,[lon1, lat1, lon2, lat2])

    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = (math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return EARTH_RADIUS_MILES * c

def sort_farms(farms_pool,step_sort):
    match step_sort:
        case 0:
            while True:
                
                print(vis_divider)
                print("1. Отсортировать по рейтингу (по убыванию)")
                print("2. Отсортировать по рейтингу (по возрастанию)")
                print("3. Отсортировать по названию (по алфавиту)")
                print("4. Отсортировать по названию (по алфавиту в обратном порядке)")
                print("0. Выход")
                print(vis_divider)

                cmd = input("> ")

                if cmd == "1":
                    printer = rating_and_feedback.rating_sort_descending(farms_pool)
                    return printer
                if cmd == "2":
                    printer = rating_and_feedback.rating_sort_ascending(farms_pool)
                    return printer
                if cmd == "3":
                    farms_pool.sort(key=lambda i:(i[1][0].isdigit(), i[1].strip().lower()))
                    printer = farms_pool
                    return printer, [], []
                if cmd == "4":
                    farms_pool.sort(key=lambda i:(i[1][0].isdigit(), i[1].strip().lower()),reverse = True)
                    printer = farms_pool
                    return printer, [], []
                elif cmd == "0":
                    break
                else:
                    print(f"Ошибка! {cmd} - не является командой")

        case 1:
            ...
def search_farm_city(datalist, city):          #Поиск по городу
    city = str(city).strip().lower()
    i = 0
    num = 0
    printer = []
    print('\n')
    print('====All found results====')
    for i in range(len(datalist)):
        if str(datalist[i].city).strip().lower() == city:
            print(f"{num+1}. {datalist[i].marketname}")
            printer.append(datalist[i])
            num += 1
    print('\n')
    while True:
        if len(printer) == 0:
            print('====No results found====')
            print('\n')
            break
        
        print(vis_divider)
        print("1. Вывести информацию по ферме")
        print("2. Отсортировать фермы")
        print("0. Выход")
        print(vis_divider)

        cmd = input("> ")

        fmid_list = []
        if cmd == "1":
            index = int(input("Введите номер интересующего маркета > ")) - 1
            if index >= len(printer):
                print('Введен несуществующий номер')
                pass
            else:
                farm_info(index,printer,header,0)
                break
        elif cmd == "2":
            printer, fmid_list, json_data = sort_farms(printer,0)
            num = 0
            
            if len(fmid_list) != 0 and len(json_data) != 0:
                printer = []
                for i in range(len(fmid_list)):
                    for j in range(len(datalist)):
                        if str(datalist[j][0]) == fmid_list[i]:
                            if json_data[fmid_list[i]]["rating"] == '':
                                print(f"{num+1}. {datalist[j][1]} | Нет оценки |")
                                printer.append(datalist[j])
                                num += 1
                            else:    
                                print(f"{num+1}. {datalist[j][1]} | {json_data[fmid_list[i]]["rating"]} |")
                                printer.append(datalist[j])
                                num += 1
            else:
                temp = printer
                printer = []
                for i in range(len(temp)):
                    print(f"{num+1}. {temp[i][1]}")
                    for j in range(len(datalist)):
                        if datalist[j][1] == temp[i][1]:
                            printer.append(datalist[j])
                    num += 1
        elif cmd == "0":
            break
        else:
            print(f"Ошибка! {cmd} - не является командой")

def search_farm_state(datalist, state):         #Поиск по штату
    state = str(state).strip().lower()
    i = 0
    num = 0
    printer = []
    print('\n')
    print('====All found results====')
    for i in range(len(datalist)):
        if str(datalist[i].state).strip().lower() == state:
            print(f"{num+1}. {datalist[i].marketname}")
            printer.append(datalist[i])
            num += 1
    print('\n')
    while True:
        if len(printer) == 0:
            print('====No results found====')
            print('\n')
            break
        
        print(vis_divider)
        print("1. Вывести информацию по ферме")
        print("0. Выход")
        print(vis_divider)

        cmd = input("> ")

        if cmd == "1":
            index = int(input("Введите номер интересующего маркета > ")) - 1
            if index >= len(printer):
                print('Введен несуществующий номер')
                pass
            else:
                farm_info(index,printer,header,0)
                break
        elif cmd == "0":
            break
        else:
            print(f"Ошибка! {cmd} - не является командой")

def search_farm_zipcode(datalist, zipcode, radius, zip_list):         #Поиск по почтовому индексу
    
    if radius >= 10000:
        radius = 10000

    zipcode = str(zipcode).strip().lower()
    i = 0
    num = 0
    printer = []
    print('\n')
    print('====All found results====')
    for i in range(len(zip_list)): 

        # if str(zip_codes[i][0]).strip().lower() == zipcode:
        #     index = i
        #     break
        # else:
        #     index = 999999
        if str(zip_list[i].zip_code).strip().lower() == zipcode:
            index = i
            zip_code_found = True
            break
        else:
            index = 999999
            printer = []
            zip_code_found = False
    i = 999999
    dist_list = []

    if index != 0 and zip_code_found:
        print(f"<{vis_divider}>")
        print(f"В радиусе {radius} миль от {zip_list[index].city}, {zip_list[index].county}, {zip_list[index].state} найдены следующие маркеты: ")
        print(f"\n")
        for i in range(len(datalist)): 
            if radius != 0 :
                dist = search_in_radius(zip_list[index].longitude,zip_list[index].latitude,datalist[i].longitude,datalist[i].latitude)
                if dist <= radius:
                   # print(f"{num+1}. {datalist[i][1]} | in {dist:.2f} miles away |")
                    printer.append(datalist[i])
                    dist_list.append([num,dist])
                    num += 1
                elif dist == 10000:
                    #print(f"{num+1}. {datalist[i][1]} | No coordinates |")
                    printer.append(datalist[i])
                    dist_list.append([num,dist])
                    num += 1
            else:
                if str(datalist[i].zip_code).strip().lower() == zipcode:
                    #print(f"{num+1}. {datalist[i][1]}")
                    printer.append(datalist[i])
                    num += 1
       
        temp = []           
        for i in range(len(dist_list)):  
                for j in range(0, len(dist_list)-i-1):
                    rating1 = float(dist_list[j][1]) if dist_list[j][1] != '' else 0
                    rating2 = float(dist_list[j+1][1]) if dist_list[j+1][1] != '' else 0
                    if rating1 > rating2:
                        temp = dist_list[j]
                        dist_list[j] = dist_list[j+1]
                        dist_list[j+1] = temp
        temp = []
        num = 0
        for i in range(len(dist_list)):
            temp.append(printer[int(dist_list[i][0])])
            
            if dist_list[i][1] != 10000:
                print(f"{num+1}. {temp[i].marketname.strip()} | in {dist_list[i][1]:.2f} miles away |")
                num += 1
            else:
                print(f"{num+1}. {temp[i].marketname.strip()} | No coordinates |")
                num += 1
        printer = temp

    print('\n')
    while True:
        if len(printer) == 0:
            print('====No results found====')
            print('\n')
            break

        print(vis_divider)
        print("1. Вывести информацию по ферме")
        print("0. Выход")
        print(vis_divider)

        cmd = input("> ")

        if cmd == "1":
            index = int(input("Введите номер интересующего маркета > ")) - 1
            if index >= len(printer):
                print('Введен несуществующий номер')
                pass
            else:
                farm_info(index,printer,header,0)
                break
        elif cmd == "0":
            break
        else:
            print(f"Ошибка! {cmd} - не является командой")


def search_farm():                          #Поиск фермы/маркета
    while True:
        print(vis_divider)
        print("1. Найти по городу")
        print("2. Найти по штату")
        print("3. Найти по почтовому индексу")
        print("0. Выход")
        print(vis_divider)

        cmd = input("> ")

        if cmd == "1":
            city = str(input("Введите интересующий город > "))
            search_farm_city(farm_data, city)
        elif cmd == "2":
            state = str(input("Введите интересующий штат > "))
            search_farm_state(farm_data, state)
        elif cmd == "3":
            radius = input("В радиусе скольки миль выполнить поиск? \n Для пропуска нажмите Enter > ")
            if len(radius) == 0:
                radius = int(0)
            else:
                radius = int(radius)
            zipcode = str(input("Введите интересующий почтовый индекс > "))
            search_farm_zipcode(farm_data, zipcode, radius, zip_list)
        elif cmd == "0":
            break
        else:
            print(f"Ошибка! {cmd} - не является командой")

def farm_info(index,datalist, header, page):        #Вывод информации по выбранной ферме/маркету
    #index
    #Array/List of data
    #Page
    index = int(index)
    page = int(page)
    print('\n')
    print("====Requested INFO====")
    print(datalist[index+(page*20)].market)
    print('====Work schedule====')
    print(datalist[index+(page*20)].date_time)
    print('====Media====')
    print(datalist[index+(page*20)].media)
    print('====Payment method====')
    print(datalist[index+(page*20)].payment_method)
    print('====Available goods====')
    print(datalist[index+(page*20)].products)

    # for i in range(len(datalist[index+(page*20)])):
    #     if header[i] == 'Credit':
    #         print('====Payment method====')
    #     elif header[i] == 'Organic':
    #         print('====Available goods====')

    #     if str(datalist[index+(page*20)][i]) != ''and str(datalist[index+(page*20)][i]) != 'N':
    #         if str(datalist[index+(page*20)][i]) == 'Y':
    #             print(f"{header[i]}")
    #         else:
    #             print(f"{header[i]}: {str(datalist[index+(page*20)][i]).strip()}")
    #     else:
    #         if header[i] == 'Credit':
    #             print('Cash only')
    #         continue
    print("======================\n")

               


    while True:
        print(vis_divider)
        print("1. Посмотреть отзывы")
        print("2. Оставить отзыв")
        print("0. Выход")
        print(vis_divider)

        cmd = input("> ")
        
        if cmd == "1":
            rating_and_feedback.rating(datalist[index].fmid,[],0)
        elif cmd == "2" and user_auth_done:
            rating_and_feedback.rating(datalist[index].fmid,curr_user,2)
        elif cmd == "0":
            break
        else:
            if cmd == "2" and not user_auth_done:
                print(f"Для оставленния отзыва выполните аутентификацию")
            else:
                print(f"Ошибка! {cmd} - не является командой")



def Farm_list():                    #Вывод списка ферма/маркетов в страницах
    #print(len(farm_data))
    pages_amount = int((len(farm_data)+1)/20)
    #print(pages_amount)
    page = 0
    work = True
    while True:
        if work == True:
            print(f"======Page {page+1} of {pages_amount}======\n")
            i = page * 20
            printer = []
            num = 0
            print(f"| {header[1]} |")
            for i in range(i,i + 20):
                num += 1
                print(f"{num}. | {str(farm_data[i].marketname).strip()} |")
                printer.append(farm_data[i].marketname)

            with open(f'Page{page+1}.csv', 'w', encoding='utf-8') as file:
                file.write(f"index, {header[1]}\n")
                for i in range(len(printer)):
                    file.write(f"{i} , {printer[i]}\n")
            work = False
        print(vis_divider)
        print("1. Предыдущая страница")
        print("2. Следующая страница")
        print("3. Информация по маркету")
        print("0. Выход в главное меню")
        print(vis_divider)

        cmd = input("> ")

        if cmd == "1":
            if page == 0:
                page = 0
            else:
                page -= 1
                work = True
        elif cmd == "2":
            if page == 84:
                page = 84
            else:
                page += 1
                work = True
        elif cmd == "3":
            index = int(input("Введите индекс интересующего маркета > ")) - 1
            farm_info(index,farm_data,header,page)
        elif cmd == "0":
            break
        else:
            print(f"Ошибка! {cmd} - не является командой")    

def main():
    while True:
        print(vis_divider)
        print("1. Список всех фермерских рынков в стране")
        print("2. Найти ферму")
        print("3. Регистрация/Аутентификация")
        print("0. Выход")
        print(vis_divider)

        cmd = input("> ")

        if cmd == "1":
            Farm_list()
        elif cmd == "2":
            search_farm()
        elif cmd == "3":
            global user_auth_done, curr_user
            user_auth_done, curr_user = authenticationOOP.auth_oop(user_auth_done, curr_user)
        elif cmd == "0":
            break
        else:
            print(f"Ошибка! {cmd} - не является командой")

main()