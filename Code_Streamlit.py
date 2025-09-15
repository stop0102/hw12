import streamlit as st
import plotly.express as px
import pandas as pd
import numpy as np
import requests
from bs4 import BeautifulSoup
import pandas as pd
from bs4 import BeautifulSoup
import pandas as pd
import time
import matplotlib.pyplot as plt
import seaborn as sns

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


if __name__ == "__main__":


  st.title('Title')

with st.form('form1', clear_on_submit = True):
    submitted1 = st.form_submit_button('Recruit Searching')
    
    if submitted1:
      service = Service(executable_path=ChromeDriverManager().install())
      driver = webdriver.Chrome(service=service)
      
      driver.get("https://www.jobkorea.co.kr/Search/?stext=데이터분석")

      html = driver.page_source
      soup = BeautifulSoup(html, "html.parser")

      box = soup.find('div', class_='Flex_display_flex__i0l0hl2 Flex_gap_space40__i0l0hl14 Flex_direction_column__i0l0hl4')
      divs = box.find_all('div',class_='Flex_display_flex__i0l0hl2 Flex_direction_column__i0l0hl4 h7nnv10')
      site_list=[]
      company_list=[]
      recruit_list=[]
      detail_list=[]
      url_list=[]

      for div in divs:
        who = div.find('div', class_='Flex_display_flex__i0l0hl2 Flex_align_center__i0l0hl8 Flex_justify_space-between__i0l0hlf styles_mb_space4__dk46ts23')
        company = who.find('span').text

        title = div.find('a',class_='sn28bt0')
        recruit = title.find_all('span')[1].text
        url = title['href']

    
        details = div.find('div',class_='Flex_display_flex__i0l0hl2 Flex_direction_column__i0l0hl4')
        detail_spans = details.find_all('span')
        detail = [span.text for span in detail_spans]  

        site_list.append('Job_Korea')
        company_list.append(company)
        recruit_list.append(recruit)
        detail_list.append(detail)
        url_list.append(url)

      data = {'Site': site_list,'Col_Company': company_list, 'Col_Recruit':recruit_list,'Col_detail':detail_list,'Col_url':url_list}
      df1 = pd.DataFrame(data)

      pd.set_option('display.max_colwidth', None)  
      driver.quit()

      driver = webdriver.Chrome()
      driver.get("https://www.saramin.co.kr/zf_user/search?searchword=%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%B6%84%EC%84%9D&go=&flag=n&searchMode=1&searchType=search&search_done=y&search_optional_item=n")

      html = driver.page_source
      soup = BeautifulSoup(html, "html.parser")

      box = soup.find('div', class_='content')
      divs = box.find_all('div',class_='item_recruit')
      site_list=[]
      company_list=[]
      recruit_list=[]
      detail_list=[]
      url_list=[]

      for div in divs:
        company = div.find('strong', class_='corp_name').text.strip()

        title = div.find('h2',class_='job_tit')
        recruit = title.find('a')['title']
        url = 'https://www.saramin.co.kr'+ title.find('a')['href']

    
        details = div.find('div',class_='job_condition')
        detail_spans = details.find_all('span')
        detail = [span.text for span in detail_spans]  

        site_list.append('Saramin')
        company_list.append(company)
        recruit_list.append(recruit)
        detail_list.append(detail)
        url_list.append(url)

      data = {'Site': site_list,'Col_Company': company_list, 'Col_Recruit':recruit_list,'Col_detail':detail_list,'Col_url':url_list}
      df2 = pd.DataFrame(data)

      pd.set_option('display.max_colwidth', None)  
      driver.quit()

      df=pd.concat([df1,df2]).reset_index(drop=True)
      st.dataframe(df)

      group_df=df.groupby('Site')['Col_Recruit'].count().reset_index().rename(columns={'Col_Recruit':'Count'})
      group_df['Ratio']=round(group_df['Count']/group_df['Count'].sum()*100,2)
      st.dataframe(group_df)

      st.subheader('Recruitment Ratio')
      fig,ax=plt.subplots()
      wedges, texts, autotexts = ax.pie(group_df['Ratio'],autopct='%1.1f%%')
      ax.legend(wedges, group_df['Site'],loc='upper right')
      st.pyplot(fig)