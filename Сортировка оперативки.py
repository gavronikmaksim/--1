import requests

# Ссылка на айпи каталога 
url = "https://catalog.onliner.by/sdapi/catalog.api/search/dram"

# Отправляем запрос на сервер
response = requests.get(url)

data = response.json()
    
# Достаем список товаров
products = data["products"]
    
# Перебираем каждый товар
for number, item in enumerate(products, start=1):
    name = item["full_name"]                            # Название модели
    specs = item["description"]                         # Характеристики
    price = item["prices"]["price_min"]["amount"]       # Минимальная цена
    currency = item["prices"]["price_min"]["currency"]  # Валюта (BYN)
    link = item["html_url"]                             # Ссылка на товар
        
    # Красиво выводим результат в консоль
    print(f"{number}. {name}. Описание: {specs}. Цена от: {price} {currency} Ссылка: {link}")   

