import numpy as np
import pandas as pd
import csv

df=pd.read_csv("day02_usage.csv")

l1=list(df.columns[1:5])
#arr = [df[f"{i}"].to_numpy() for i in l1]
arr=df[l1].to_numpy()
#n_arr=np.array(arr)
print(arr)
print(arr.shape)

per_app=arr.sum(axis=0)
per_day=arr.sum(axis=1)
avg_app=np.round(arr.mean(axis=0),2)
avg_day=np.round(arr.mean(axis=1),2)
max_app=arr.max(axis=0)
max_day=arr.max(axis=1)
min_app=arr.min(axis=0)
min_day=arr.min(axis=1)

#step C
winners=np.array(l1)[arr.argmax(axis=1)]
print(winners)

#Unique Values
unq,c=np.unique(winners, return_counts=True)
print(dict(zip(unq,c.tolist())))

#step D
#share=arr/per_day its giving error so we need to change 1D array to 2D ARRAY(per_day)
share=arr/per_day[:,None]*100    #np,newAxis add new axis to array,here [:,]used to select elements along axis=1   , used to access the another row using broadcasting
print(np.round(share,2))  

per_app_max=arr.max(axis=0)
share2=arr/per_app_max[None,:]
print(np.round(share2,2))       #None adds a new Axis here

weekend=(df["Day"]%7==6) | (df["Day"]%7==0)
print(df[weekend].mean(axis=0))
print(df[~weekend].mean(axis=0))


