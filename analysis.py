import numpy as np
import pandas as pd
import csv

df=pd.read_csv("day02_usage.csv")
day=df["Day"].to_numpy()
chat=df["Chat"].to_numpy()
video=df["Video"].to_numpy()
study=df["Study"].to_numpy()
games=df["Games"].to_numpy()

print(len(games))

print("Total Minutes of Chat : ",chat.sum())
print("Total Minutes of day : ",day.sum())
print("Total Minutes of Video : ",video.sum())
print("Total Minutes of Study : ",study.sum())
print("Total Minutes of Games : ",games.sum())

print("Average time on Day : ",np.round(day.mean(),1))
print("Average time on Chat : ",np.round(chat.mean(),1))
print("Average time on Video : ",np.round(video.mean(),1))
print("Average time on Study : ",np.round(study.mean(),1))
print("Average time on Games : ",np.round(games.mean(),1))

eff=study-games
print(eff.argmax()+1)
print(eff.argmin()+1)

#Which app won each day
names=["Chat","Video","Study","Games"]
winners=[]
for i in range(len(chat)):
    day_values=[chat[i],video[i],study[i],games[i]]
    best=0
    for j in range(len(names)):
        if day_values[j]>day_values[best]:
            best=j
        winners.append(names[best])
        
#share of each day did each app take
day_total=chat+games+study+video
chat_share=(chat/day_total)*100
video_share=(video/day_total)*100
games_share=(games/day_total)*100
study_share=(study/day_total)*100

for i in range(1,4):
    print(chat_share[i],video_share[i],games_share[i],study_share[i])