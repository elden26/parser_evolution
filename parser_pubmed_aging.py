#Парсер статей из пабмеда по теме "старение"

from bs4 import BeautifulSoup
import requests 
import time 
from fake_useragent import UserAgent

#делаем рандомные headers чтобы парсинг не блокировали 
one_time_agent = UserAgent() #создаем переменную с разовыми заголовками
random_user_agent = one_time_agent.random #выбираем заголовок рандомно
headers = {'UserAgent' : random_user_agent}

base_url = "https://pubmed.ncbi.nlm.nih.gov"  

for page_num in range(1, 4): #цикл определяет количество страниц для парсинга
    url = (              #собираем URL 
        f'{base_url}'
        f'?term=aging'
        f'&page={page_num}')

    print(f'Parsing in process, page {page_num}...')
    print()

    #загружаем HHTP, используем сгенерированный заголовок
    response = requests.get(url, headers=headers) 
    #проверяем была ли загрузка успешня (HTTP код 200), если нет - выводим
    #сообщение об ошибке 
    if response.status_code != 200: 
        print(f'Error request on page {page_num}')
        continue 
    
    #непосредственно парсинг с Beautifulsoup
    soup = BeautifulSoup(response.text, 'html.parser')
    articles = soup.select('article')
    for article in articles:
        title = article.select_one('.docsum-title')
        year = article.select_one('.docsum-journal-citation.short-journal-citation').text[-5:-1]
        link = 'https://pubmed.ncbi.nlm.nih.gov' + article.select_one('a').get('href')
        abstract = article.select_one('.full-view-snippet')
        print(f'Title: {title.text.strip()}\nYear: {year}\n'
              f'Link: {link}\nAbctract:\n{abstract.text.strip()}')
        print()

time.sleep(2) #временная задержка для незаметного парсинга

