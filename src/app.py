import requests
from bs4 import BeautifulSoup


url= 'https://www.python.org/'

response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

#print(soup)

'''latest_news_items = soup.find_all('div', attrs={'class': "medium-widget blog-widget"})

print('len: ',len(latest_news_items))
print(latest_news_items)


#titles = latest_news_items[0].find_all('a')
titles = latest_news_items[0].find_all('time')

for title in titles:
    print(title.get_text())
    #print(title.get('href'))
    print(title.get('datetime'))
    print('---'*15)
'''

titles_event = soup.select('div.medium-widget.event-widget.last ul.menu a')
titles_time = soup.select('div.medium-widget.event-widget.last ul.menu time')


for i in range(len(titles_event)):
    print(titles_event[i].get_text())
    print(titles_time[i].get_text())
    print('---'*15)



