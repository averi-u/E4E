import pandas as pd 
#pandas.__version__
import numpy as np
from pathlib import Path 

def stratifiedSample(csv_path): #pass in the file path 
    # df = pd.read_csv('/Users/zhizhenyu/Desktop/Project/E4E/Intro Assignment/Peru_2019_AudioMoth_Data_Full.csv')
    df = pd.read_csv(csv_path)

    #The first strata layer to be represented by each Audiomoth device.
    df1 = df
    while True: 
        s = df1['AudioMothCode'].sample(n=1, replace=False, random_state=1)
        tempstr = str(s)[9:14]
        if "AM-21" in tempstr:
            continue
        if "AM-19" in tempstr:
            continue
        if "AM-28" in tempstr:
            continue
        if "AM-8" in tempstr:
            continue
        listAM = df[df['AudioMothCode'] == tempstr]
        cnt = len(listAM.index)
        if cnt >= 24:
            break

    list1 = df[(df['Duration'] >= 60) & (df['AudioMothCode'] == tempstr) 
               & (df['StartDateTime'] >= "16.06.2019 00:00") & (df['StartDateTime'] < "16.06.2019 01:00")]
    out_csv = list1.sample(n=1, replace=False, random_state=1)  

    i = 1
    while (i < 9):
        lists = df[(df['Duration'] >= 60) & (df['AudioMothCode'] == tempstr)
               & (df['StartDateTime'] >= ("16.06.2019 0"+str(i)+":00")) 
                  & (df['StartDateTime'] < ("16.06.2019 0"+str(i+1)+":00"))]
        if (len(lists) != 0):
            li = lists.sample()
            out_csv = out_csv.append(li)
        i=i+1
    while (i < 24):
        lists = df[(df['Duration'] >= 60) & (df['AudioMothCode'] == tempstr)
               & (df['StartDateTime'] >= ("16.06.2019 "+str(i)+":00")) 
                  & (df['StartDateTime'] < ("16.06.2019 "+str(i+1)+":00"))]
        if (len(lists) != 0):
            li = lists.sample()
            out_csv = out_csv.append(li)
        i=i+1


    #Write to a new folder 
    # filepath = Path('/Users/zhizhenyu/Desktop/Project/E4E/Intro/out_csv.csv')
    # filepath.parent.mkdir(parents=True, exist_ok=True)  
    # out_csv.to_csv(filepath)

    out_csv.to_csv()
    if (len(out_csv) == 24):
        return True
    else :
        return False 


stratifiedSample('/Users/zhizhenyu/Desktop/Project/E4E/Intro Assignment/Peru_2019_AudioMoth_Data_Full.csv')