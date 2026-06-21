import sys




q = sys.argv[1]

link = f'https://en.prothomalo.com/route-data.json?path=%2Fsearch&q={q}&type=text%2Cteam-bio%2Clisticle%2Cphoto%2Cgallery%2Cvideo%2Clive-blog%2Cinterview'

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
res = session.get(link)

import json

res = json.loads(res.text)

stories = res['data']['stories']

parsed = []

for story in stories:
    parsed.append({
        'headline':story['headline'],
        'url':story['url']
    })

print(len(stories))

with open('prothom-alo.json','w') as f:
    json.dump(parsed,f)

