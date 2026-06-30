import requests
from bs4 import BeautifulSoup,element

baseurl = "https://anineko.to"

def soupp(url=f"{baseurl}"):
    res = requests.get(url)
    soup = BeautifulSoup(res.text,'lxml')
    return soup

def latest():
    name = []
    links = []
    url = "https://anineko.to/updates"
    soup = soupp(url)
    base = soup.find('div',class_='nv-browse-grid')
    body = base.find_all('div',class_='nv-anime-body')
    for a in body:
        temp = a.find('a')
        name.append(temp.text)
        links.append(temp['href'])
    return name,links

def search(q=""):
    temp = q.replace(" ","+")
    url = f"https://anineko.to/browser?keyword={temp}"
    name = []
    links = []
    soup = soupp(url)
    base = soup.find('div',class_='nv-browse-grid')
    if base == None:
        return "No anime found!"
    body = base.find_all('div',class_='nv-anime-body')
    if body == None:
        return "no anime found!"
    for a in body:
        temp = a.find('a')
        name.append(temp.text)
        links.append(temp['href'])
    return name,links

def epis(x:str):
    if x == None:
        return "invalid link"
    url = f"https://anineko.to{x}"
    soup = soupp(url)
    epis = []
    link = []
    base = soup.find('div',class_='nv-info-episode-grid')
    for i in base:
        if not isinstance(i, element.Tag):
            continue
        a = i.find('a')
        link.append(a['href'])
        tmp = a.find('strong')
        epis.append(tmp.text)
    return epis,link

def vid(x:str):
    url = f"https://anineko.to{x}"
    soup = soupp(url)
    body = soup.find('div',class_='server-wrap')
    if body == None:
        return "Page not found"
    btn = body.find('button',class_='nv-server-btn server-video server default')
    if btn == None:
        return "Video not found!"
    link = btn['data-video']
    return link