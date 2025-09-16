import requests#allows us to get html file, similar to browser
from bs4 import BeautifulSoup #allows us to scrape data from html
# import pprint
import pandas as pd
import csv
columns = ["fax","titula","broj"]

# def postoji(objekat,listaa):
#     for item in listaa:
#         if objekat["fax"]==item["fax"] and objekat["titula"]==item["titula"]:
#             item["broj"]+=1
#         else:
#             listaa.append({"fax":objekat["fax"],"titula":objekat["titula"],"broj":1})
#     print(listaa)

# def grupisi(lista):
#     obj=[]

#     for d in lista:
#         if obj.index(d) == -1:
#             d['broj'] = 1
#             obj.append(d)

#         else:
#             for i in obj:
#                 if i['fax'] == d['fax']:
#                     i['broj'] += 1


#     return obj 


# lista_p=[{"fax":"nsjadn","titula":"sdjan","broj":-1}]


filename = 'rj.csv'
try:
    with open(filename, 'r', encoding="utf-8",newline='') as csvfile:
        #csvreader = csv.reader(csvfile)
        csvreader = csv.DictReader(csvfile)
        for row in csvreader:
            postoji(row,lista_p)

except Exception as e:
    print(e)

print(grupisi(lista_p))