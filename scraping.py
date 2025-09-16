import requests#allows us to get html file, similar to browser
from bs4 import BeautifulSoup #allows us to scrape data from html
# import pprint
import pandas as pd


URL="https://{}.udg.edu.me/predavaci/"
columns = ["ime","prezime","fax","titula"]
faks='fmefb'
df=pd.DataFrame(columns=columns)



def tostr(lista):
    rj = ''
    for item in lista:
        rj += item

    return rj



lista_fakulteta=["fkt","fist","politehnika","fpn","hs","fu","fptbhe","fsm","fdm","fprn"]

# print(predavaci[0].getText())

for faks in lista_fakulteta:
    res=requests.get(URL.format(faks))
    soup=BeautifulSoup(res.text, "html.parser")
    predavaci=soup.select(".teacher-banner a" )

    for i,b in enumerate(predavaci):
        prof=predavaci[i].getText().strip().split(" ")
        prof_data = {}
        
        prof_data['titula'] = tostr(prof[:-2])
        prof_data['prezime'] = prof[-1]
        prof_data['ime'] = prof[-2]
        prof_data["fax"]=faks


        df = pd.concat([df,pd.DataFrame([prof_data])], ignore_index = True)


        
        # a=prof.replace("\\n","")
        # ka=a.replace(" ","")
        

df.to_csv('rj.csv', index=False, encoding='utf-8')

















# def sort_stories_by_votes(hnlist):
#     return sorted(hnlist,key=lambda k:k["votes"],reverse=True)



# def create_custom_hn(links,subtext):
#     hn=[]
#     for inx, item in enumerate(links):
#         title=links[inx].getText()
#         href=links[inx].get("href",None)
#         vote=subtext[inx].select(".score")    
#         if len(vote):
#             points=int(vote[0].getText().replace("points",""))
#             #print(points)
#             if points>99:
#                 hn.append({"title":title,"link":href, "votes":points})
#     return sort_stories_by_votes(hn)

# pprint.pprint(create_custom_hn(mega_links,mega_subtext))

