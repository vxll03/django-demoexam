import pandas as pd

from demoekz.models import MaterialType, Partner, PartnerProduct, Product, ProductType

# Щас мы делаем скрипт для импорта в БД здесь

def fill_pt(filename):
    df = pd.read_excel(filename)
    for _, row in df.iterrows(): # Построчная итерация по EXCEL файлу
        try:
            ProductType.objects.get_or_create( # Создает запись если еще нет в БД
                type=row['Тип продукции'],
                coefficient=row['Коэффициент типа продукции']
            )
        except Exception as e:
            print(f'Ошибка: {e}')


def fill_mt(filename):
    df = pd.read_excel(filename)
    for _, row in df.iterrows():
        try:
            MaterialType.objects.get_or_create(
                type=row['Тип материала'],
                brak=row['Процент брака материала '] # вот тут пробел оставляем, так как без него сломается
            )
        except Exception as e:
            print(f'Ошибка: {e}')


def fill_p(filename):
    df = pd.read_excel(filename)
    for _, row in df.iterrows():
        try:
            type = ProductType.objects.get(type=row['Тип продукции'])
            Product.objects.get_or_create(
                type=type,
                name=row['Наименование продукции'],
                articul=row['Артикул'],
                min_price=row['Минимальная стоимость для партнера']
            )
        except Exception as e:
            print(f'Ошибка: {e}')


def fill_partner(filename):
    df = pd.read_excel(filename)
    for _, row in df.iterrows():
        try:
            Partner.objects.get_or_create(
                type=row['Тип партнера'],
                name=row['Наименование партнера'],
                director=row['Директор'],
                email=row['Электронная почта партнера'],
                phone=row['Телефон партнера'],
                address=row['Юридический адрес партнера'],
                inn=row['ИНН'],
                rating=row['Рейтинг']
            )
        except Exception as e:
            print(f'Ошибка: {e}')


def fill_pm(filename):
    df = pd.read_excel(filename)
    for _, row in df.iterrows():
        try:
            partner = Partner.objects.get(name=row['Наименование партнера'])
            product = Product.objects.get(name=row['Продукция'])
            PartnerProduct.objects.get_or_create(
                partner=partner,
                product=product,
                quantity=row['Количество продукции']
            )
        except Exception as e:
            print(f'Ошибка: {e}')


def fill_all():
    fill_pt('Product_type_import.xlsx')
    fill_mt('Material_type_import.xlsx')
    fill_p('Products_import.xlsx')
    fill_partner('Partners_import.xlsx')
    fill_pm('Partner_products_request_import.xlsx')