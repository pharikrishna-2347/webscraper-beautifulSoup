import pandas as pd
import numpy as np
import requests
from bs4 import BeautifulSoup

final=pd.DataFrame()
for num in range(1,11):
    url='https://www.ambitionbox.com/list-of-companies?page={}'.format(num)
    headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Connection": "keep-alive",
    }
    webpage=requests.get(url,headers=headers).text
    soup=BeautifulSoup(webpage,'lxml')
    company=soup.find_all('div',class_='companyCardWrapper__primaryInformation')
    name=[]
    rating=[]
    ctype=[]
    locations=[]
    highly_rated_for=[]
    critically_rated_for=[]
    for i in company:
        name.append(i.find('h2',class_='companyCardWrapper__companyName').text.strip())
        rating.append(i.find('div',{'style':'height:auto;'}).text.strip())
        a=(i.find('span',class_='companyCardWrapper__interLinking').text.strip()).split('|')
        ctype.append(a[0])
        try:
            locations.append(a[1])
        except:
            locations.append(np.nan)
        b=i.find_all('span',class_='companyCardWrapper__ratingValues')
        if len(b)==2:
            highly_rated_for.append(b[0].text.strip())
            critically_rated_for.append(b[1].text.strip())
        elif len(b)==1:
            highly_rated_for.append(np.nan)
            critically_rated_for.append(b[0].text.strip())
        else:
            highly_rated_for.append(np.nan)
            critically_rated_for.append(np.nan)
            
        d={'Name':name,'Rating(out of 5)':rating,'Type':ctype,'Locations':locations,'Highly Rated For':highly_rated_for,'Critically Rated For':critically_rated_for}
        df=pd.DataFrame(d)
        final = pd.concat([final, df], ignore_index=True)
        final = final.drop_duplicates()
