import pandas as pd
di={"name":["cheetah","sher","modi"],
    "roll_no":[69,2,45],
    "branch":["it","jungle","election"]}
s1=pd.DataFrame(di,[1,2,3])
s1.to_csv("mydata.csv")
print(s1)


