import requests

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Accept-Encoding': 'gzip, deflate, br',
    'DNT': '1',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
}

session = requests.Session()
session.headers.update(headers)

link = 'https://en.prothomalo.com/bangladesh/accident/5r71v68lis'


res = session.get(link)
html = res.text

from bs4 import BeautifulSoup

soup = BeautifulSoup(html,'html.parser')

story_title = soup.find(class_='IiRps').text

print(f'Story Title: {story_title}')
print(f'Story subtitle: {soup.find('.Ibzfy p')}.text')
print(f'Story card: ')




