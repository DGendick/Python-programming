# FMID
# MarketName
# Website
# Facebook
# Twitter
# Youtube
# OtherMedia
# street
# city
# County
# State
# zip
# Season1Date
# Season1Time
# Season2Date
# Season2Time
# Season3Date
# Season3Time
# Season4Date
# Season4Time
# x
# y
# Location
# Credit
# WIC
# WICcash
# SFMNP
# SNAP
# Organic
# Bakedgoods
# Cheese
# Crafts
# Flowers
# Eggs
# Seafood
# Herbs
# Vegetables
# Honey
# Jams
# Maple
# Meat
# Nursery
# Nuts
# Plants
# Poultry
# Prepared
# Soap
# Trees
# Wine
# Coffee
# Beans
# Fruits
# Grains
# Juices
# Mushrooms
# PetFood
# Tofu
# WildHarvested
# updateTime
class PaymentMethod:
    def __init__(
        self,
        Credit=False,
        WIC=False,
        WICcash=False,
        SFMNP=False,
        SNAP=False
    ):
        self.Credit = Credit
        self.WIC = WIC
        self.WICcash = WICcash
        self.SFMNP = SFMNP
        self.SNAP = SNAP
    
    def __str__(self):
        result = (
            (f"Credit: {self.Credit}\n" if self.Credit else "") +
            (f"WIC: {self.WIC}\n" if self.WIC else "") +
            (f"WICcash: {self.WICcash}\n" if self.WICcash else "") +
            (f"SFMNP: {self.SFMNP}\n" if self.SFMNP else "") +
            (f"SNAP: {self.SNAP}\n" if self.SNAP else "") 
        )
        return result if result else "Cash Only"

class Media:
    def __init__(
        self,
        website=None,
        facebook=None,
        twitter=None,
        youtube=None,
        otherMedia=None
    ):
        self.Website = website
        self.Facebook = facebook
        self.Twitter = twitter
        self.Youtube = youtube
        self.OtherMedia = otherMedia
    def __str__(self):
        return(
            (f"Website: {self.Website}\n" if self.Website else "") +
            (f"Facebook: {self.Facebook}\n" if self.Facebook else "") +
            (f"Twitter: {self.Twitter}\n" if self.Twitter else "") +
            (f"Youtube: {self.Youtube}\n" if self.Youtube else "") +
            (f"OtherMedia: {self.OtherMedia}\n" if self.OtherMedia else "") 
        )
       


class DateTime:
    def __init__(
        self,
        season1date=None,
        season1time=None,
        season2date=None,
        season2time=None,
        season3date=None,
        season3time=None,
        season4date=None,
        season4time=None
    ):
        self.Season1Date = season1date
        self.Season1Time = season1time
        self.Season2Date = season2date
        self.Season2Time = season2time
        self.Season3Date = season3date
        self.Season3Time = season3time
        self.Season4Date = season4date
        self.Season4Time = season4time
    
    def __str__(self):
        return (
            (f"Season1Date: {self.Season1Date}\n" if self.Season1Date else "") +
            (f"Season1Time: {self.Season1Time}\n" if self.Season1Time else "") +
            (f"Season2Date: {self.Season2Date}\n" if self.Season2Date else "") +
            (f"Season2Time: {self.Season2Time}\n" if self.Season2Time else "") +
            (f"Season3Date: {self.Season3Date}\n" if self.Season3Date else "") +
            (f"Season3Time: {self.Season3Time}\n" if self.Season3Time else "") +
            (f"Season4Date: {self.Season4Date}\n" if self.Season4Date else "") +
            (f"Season4Time: {self.Season4Time}\n" if self.Season4Time else "")

        )

class Products:
    def __init__(
        self,
        Organic=False,
        Bakedgoods=False,
        Cheese=False,
        Crafts=False,
        Flowers=False,
        Eggs=False,
        Seafood=False,
        Herbs=False,
        Vegetables=False,
        Honey=False,
        Jams=False,
        Maple=False,
        Meat=False,
        Nursery=False,
        Nuts=False,
        Plants=False,
        Poultry=False,
        Prepared=False,
        Soap=False,
        Trees=False,
        Wine=False,
        Coffee=False,
        Beans=False,
        Fruits=False,
        Grains=False,
        Juices=False,
        Mushrooms=False,
        PetFood=False,
        Tofu=False,
        WildHarvested=False
    ):
        self.Organic = Organic
        self.Bakedgoods = Bakedgoods
        self.Cheese = Cheese
        self.Crafts = Crafts
        self.Flowers = Flowers
        self.Eggs = Eggs
        self.Seafood = Seafood
        self.Herbs = Herbs
        self.Vegetables = Vegetables
        self.Honey = Honey
        self.Jams = Jams
        self.Maple = Maple
        self.Meat = Meat
        self.Nursery = Nursery
        self.Nuts = Nuts
        self.Plants = Plants
        self.Poultry = Poultry
        self.Prepared = Prepared
        self.Soap = Soap
        self.Trees = Trees
        self.Wine = Wine
        self.Coffee = Coffee
        self.Beans = Beans
        self.Fruits = Fruits
        self.Grains = Grains
        self.Juices = Juices
        self.Mushrooms = Mushrooms
        self.PetFood = PetFood
        self.Tofu = Tofu
        self.WildHarvested = WildHarvested

    def __str__(self):
        products = [
        f"Organic: {self.Organic}" if self.Organic else "",
        f"Bakedgoods: {self.Bakedgoods}" if self.Bakedgoods else "",
        f"Cheese: {self.Cheese}" if self.Cheese else "",
        f"Crafts: {self.Crafts}" if self.Crafts  else "",
        f"Flowers: {self.Flowers}" if self.Flowers  else "",
        f"Eggs: {self.Eggs}" if self.Eggs  else "",
        f"Seafood: {self.Seafood}" if self.Seafood  else "",
        f"Herbs: {self.Herbs}" if self.Herbs  else "",
        f"Vegetables: {self.Vegetables}" if self.Vegetables  else "",
        f"Honey: {self.Honey}" if self.Honey  else "",
        f"Jams: {self.Jams}" if self.Jams  else "",
        f"Maple: {self.Maple}" if self.Maple  else "",
        f"Meat: {self.Meat}" if self.Meat  else "",
        f"Nursery: {self.Nursery}" if self.Nursery  else "",
        f"Nuts: {self.Nuts}" if self.Nuts  else "",
        f"Plants: {self.Plants}" if self.Plants  else "",
        f"Poultry: {self.Poultry}" if self.Poultry  else "",
        f"Prepared: {self.Prepared}" if self.Prepared  else "",
        f"Soap: {self.Soap}" if self.Soap  else "",
        f"Trees: {self.Trees}" if self.Trees  else "",
        f"Wine: {self.Wine}" if self.Wine  else "",
        f"Coffee: {self.Coffee}" if self.Coffee  else "",
        f"Beans: {self.Beans}" if self.Beans  else "",
        f"Fruits: {self.Fruits}" if self.Fruits  else "",
        f"Grains: {self.Grains}" if self.Grains  else "",
        f"Juices: {self.Juices}" if self.Juices  else "",
        f"Mushrooms: {self.Mushrooms}" if self.Mushrooms  else "",
        f"PetFood: {self.PetFood}" if self.PetFood  else "",
        f"Tofu: {self.Tofu}" if self.Tofu  else "",
        f"WildHarvested: {self.WildHarvested}" if self.WildHarvested  else "",
    ]
        return "\n".join(filter(None, products)) or "No products"

class Market:
    def __init__(self,fmid,marketname, street, city, county, state, zip_code, longitude, latitude):
        self._fmid = fmid
        self._marketname = marketname.strip()
        self._street = street
        self._city = city
        self._county = county
        self._state = state
        self._zip_code = zip_code
        self._longitude = longitude
        self._latitude = latitude
        self._media = Media()
        self._date_time = DateTime()
        self._payment_method = PaymentMethod()
        self._products = Products()
    
    @property    
    def fmid(self):
        return self._fmid    
    
    @property    
    def city(self):
        return self._city
    
    @property    
    def state(self):
        return self._state

    @property    
    def zip_code(self):
        return self._zip_code

    @property    
    def longitude(self):
        return self._longitude     

    @property    
    def latitude(self):
        return self._latitude          

    @property
    def market(self):
        return( f"MarketName: {self._marketname}\n"
                f"FMID: {self._fmid}\n" 
                f"Street: {self._street}\n" 
                f"City: {self._city}\n"
                f"County: {self._county}\n" 
                f"State: {self._state}\n"
                f"Zip_code: {self._zip_code}\n"
                f"Latitude: {self._latitude}\n"
                f"Longitude: {self._longitude}\n")

    @property
    def marketname(self):
       return self._marketname

    @property
    def media(self):
       return self._media

    @media.setter
    def media(self, value):
        self._media = value

    @property
    def date_time(self):
       return self._date_time
    
    @date_time.setter
    def date_time(self, value):
        self._date_time = value

    @property
    def payment_method(self):
        return self._payment_method

    @payment_method.setter
    def payment_method(self, value):
        self._payment_method = value

    @property
    def products(self):
       return self._products

    @products.setter
    def products(self, value):
        self._products = value



def read_csv(filename):
    i = 0
    header = []
    farm_org_data = []
    farm_data = []
   
    for line in open(filename).read().split("\n"):
        # --- ПРОПУСКАЕМ ПУСТЫЕ СТРОКИ ---
        if not line.strip():
            continue
        # --- КОНЕЦ ПРОВЕРКИ ---
        
        # Парсим строку с учетом кавычек
        m = []
        current = ''
        in_quotes = False
        
        for char in line:
            if char == '"':
                in_quotes = not in_quotes
            elif char == ',' and not in_quotes:
                m.append(current)
                current = ''
            else:
                current += char
        m.append(current)
        
        i += 1
        
        if i == 1:
            # Заголовок
            for val in m:
                header.append(val)
        else:
            farm_org_data = []
            
            # Идем по всем колонкам заголовка
            for idx in range(0, len(header)):
                # Если в m есть значение для этого индекса - берем его
                if idx < len(m):
                    val = m[idx]
                else:
                    val = ''
                
                # Для координат x и y конвертируем в числа
                if header[idx] in ("x", "y"):
                    if val.strip() != "":
                        val = float(val)
                    else:
                        val = None
                
                farm_org_data.append(val)
            farm_data.append(farm_org_data)
    
    return farm_data, header

def read_csv_oop(filename):
    i = 0
    header = []
    farm_org_data = []
    farm_data = []
   
    for line in open(filename).read().split("\n"):
        # --- ПРОПУСКАЕМ ПУСТЫЕ СТРОКИ ---
        if not line.strip():
            continue
        # --- КОНЕЦ ПРОВЕРКИ ---
        
        # Парсим строку с учетом кавычек
        m = []
        current = ''
        in_quotes = False
        
        for char in line:
            if char == '"':
                in_quotes = not in_quotes
            elif char == ',' and not in_quotes:
                m.append(current)
                current = ''
            else:
                current += char
        m.append(current)
        
        i += 1
        
        if i == 1:
            # Заголовок
            for val in m:
                header.append(val)
        else:
                     
            # Идем по всем колонкам заголовка
            farm_data.append(Market(m[0],m[1],m[7],m[8],m[9],m[10],m[11],float(m[20])if m[20] != '' else None,float(m[21])if m[21] != '' else None))
            
                
            #заполнение media 
            for x in list(farm_data[i-2].media.__dict__):
                setattr(farm_data[i-2].media,x, m[header.index(x)])
            #заполнение payment_method 
            for x in list(farm_data[i-2].payment_method.__dict__):
                value = True if m[header.index(x)] == 'Y' else False
                setattr(farm_data[i-2].payment_method,x, value)
            #заполнение date_time 
            for x in list(farm_data[i-2].date_time.__dict__):
                setattr(farm_data[i-2].date_time,x, m[header.index(x)])
            #заполнение products 
            for x in list(farm_data[i-2].products.__dict__):
                value = True if m[header.index(x)] == 'Y' else False
                setattr(farm_data[i-2].products,x, value)

                    
                
            
    
    return farm_data, header

# Загружаем данные
""" farm_data = read_csv("export.csv")
print(type(farm_data))
print(f"Загружено строк: {len(farm_data)}")

# Сохраняем в файл
with open('output.csv', 'w', encoding='utf-8') as file:
    for row in farm_data:
        file.write(','.join(map(str, row)) + '\n') """
#print(f"File read successfully\n")

if __name__ == '__main__':
    read_csv_oop("export.csv")