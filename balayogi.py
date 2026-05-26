import pandas as pd 
#creating dataframe:
student_data ={"Name":["balayogi","ram","kick","suresh","sai"],
               "hobbies":["football","gym","swimming","badminton","chess"],
               "city":["srikakulam","vizag","hyderabad","guntur","vijayawada"],
               "collage":["CITY","SRM","JNTUK","VIT","AU"],
               "Depatment":["AI","CSE","ECE","CIVIL","EEE"],
               "Marks":[91,85,89,92,88],
               "Grades":["A","A+","B","B+","C"],

}
df=pd.DataFrame (student_data)
print(df)
print(df.select_dtypes(int))
print(df.select_dtypes(str))
print(df.select_dtypes(object))