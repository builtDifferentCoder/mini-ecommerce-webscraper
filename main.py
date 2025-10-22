from bs4 import BeautifulSoup
import requests
import json

url="https://scrapeme.live/shop/"
response=requests.get(url)
html=response.text

soup=BeautifulSoup(html,"html.parser")
titles=[]
prices=[]
products_list=soup.find("ul",class_="products").select("li",class_="product")

for product in products_list:
    title=product.find("h2").text
    price=product.find("span",class_="amount").text
    titles.append(title)
    prices.append(price)

data=dict(zip(titles,prices))

with open("data.json","w") as  f:
    json.dump(data,f,indent=4)

print(data)



