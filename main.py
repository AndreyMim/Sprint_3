import datetime

class NameError(Exception):
    def __init__(self, message='Позиция отсутствует в чеке/товарном справочнике'):
          self.message = message

    def __str__(self):
        return self.message

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items
    
    @property
    def number_items(self):
        return self.__number_items

    @property
    def item_price(self):
        return self.__item_price

    
    @number_items.setter
    def number_items(self, number):
        self.__number_items += number

    @property
    def tax_rate(self):
        return self.__tax_rate
    
    def add_item_to_cheque(self, name):
        if 0 < len(name) <= 40:
            try:
                if self.__item_price[name]:
                    self.name_items.append(name)
                    self.number_items = 1
            except KeyError:
                try:
                    raise NameError(f'Позиция "{name}" отсутствует в товарном справочнике')
                except NameError as e:
                    print(e.message)
        else:
            try:
                raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
            except ValueError as e:
                print(e)
  

    def delete_item_from_check(self, name):
        if name in self.name_items:
            self.name_items.remove(name)
            self.number_items = -1
        else:
            try:
                raise NameError(f'Позиция "{name}" отсутствует в чеке')
            except NameError as e:
                print(e)

    def check_amount(self, items = None):
        if items == None:
            items = self.name_items
        
        total = []

        discount = 0.9 if len(items) > 10 else 1
        for item in items:
            total.append(self.item_price[item])
        return round(sum(total) * discount, 2)

    def tax_calculation(self, tax = 0):
        items_percent_tax = [item for item in self.name_items if self.tax_rate.get(item) == tax]
        return round(self.check_amount(items_percent_tax) * 0.2, 2)
    
    def twenty_percent_tax_calculation(self):
        return self.tax_calculation(20)

    def ten_percent_tax_calculation(self):
        return self.tax_calculation(10)

    def total_tax(self):
        return (self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation())

    @staticmethod
    def get_telephone_number(telefon_number):
        if len(telefon_number) == 10: 
            if all('0' <= c <= '9' for c in telefon_number): 
                return(f'+7{telefon_number}')
            else:
                try:
                    raise ValueError('Необходимо ввести цифры')
                except ValueError as e:
                    return(e)
        else:
            try:
                raise ValueError('Необходимо ввести 10 цифр после "+7')
            except ValueError as e:
                return(e)

    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date_time =  [
            ['Часы', lambda x: x.hour],
            ['Минуты', lambda x: x.minute],           
            ['День', lambda x: x.day],
            ['Месяц', lambda x: x.month],             
            ['Год', lambda x: x.year],  
            ]
        for part, value in date_time:
            date_and_time.append(f'{part}: {value(now)}')
        return date_and_time


collector = OnlineSalesRegisterCollector()
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('чипсы')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('кола')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('хлеб')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('печенье')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
print(collector.check_amount())
collector.delete_item_from_check('кола')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.delete_item_from_check('кола')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
print(collector.check_amount())
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('чипсы')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('кола')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('кефир')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('молоко')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('чипсы')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('чипсы')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('чипсы')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
collector.add_item_to_cheque('чипсы')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
print(collector.check_amount())
collector.add_item_to_cheque('чипсы')
print(f"всего товаров {collector.number_items}: {collector.name_items}")
print(collector.check_amount())
print(collector.twenty_percent_tax_calculation())
print(collector.ten_percent_tax_calculation())
print(collector.total_tax())
print(OnlineSalesRegisterCollector.get_telephone_number('1234567890'))
print(OnlineSalesRegisterCollector.get_telephone_number('1234567890Lfdf'))
print(OnlineSalesRegisterCollector.get_telephone_number('12345670'))
print(OnlineSalesRegisterCollector.get_telephone_number('xxxxxxxxxx'))
print(OnlineSalesRegisterCollector.get_date_and_time())
