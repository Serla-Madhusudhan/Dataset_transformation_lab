import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import csv
df=pd.read_csv("day02_usage.csv")
l1=list(df.columns[1:5])
arr=df[l1].to_numpy()
days=df["Day"].to_numpy()
per_app=arr.sum(axis=0)
share=arr/per_app[:,None]*100
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11,8))
for i,app in enumerate(l1):
    ax1.plot(days,arr[:,i],marker="o",markersize=3,linewidth=1.6,label=app)
peak_day=int(per_app.argmax())
ax1.annotate(f"busy day: {days[peak_day]}",xy=(days[peak_day],per_app[peak_day]),xytext=(days[peak_day]+3,per_app[peak_day]+40),arrowprops=dict(arrowstyle="->"))
ax1.set_title("Daily Minutes per app - 30days",fontsize=15,fontweight="bold")
ax1.set_xlabel("Day")
ax1.set_ylabel("Minutes")
ax1.legend(ncol=4,frameon=False)
ax1.grid(alpha=0.3)
fig.savefig("abc.png") 

