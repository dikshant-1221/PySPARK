#Topics
#1.select()
#2.filter()
#3.where()
#4.distinct()
#5.dropDuplicates()
#6.Multiple conditions

data = [
    ("Rahul", 24, "Jaipur", 25000),
    ("Aman", 26, "Delhi", 30000),
    ("Rohit", 23, "Gurgaon", 22000),
    ("Priya", 25, "Jaipur", 28000),
    ("Neha", 27, "Delhi", 35000),
    ("Rahul", 24, "Jaipur", 25000),
    ("Vikas", 29, "Mumbai", 40000)
]

columns = ["Name", "Age", "City", "Salary"]

df = spark.createDataFrame(data, columns)

#display the all employee and age 
df.select("Name", "Age").show()
#find all employee in delhi 
df.filter(df.City = "Delhi").show()
#display all employee salary above to 25000
df.filter(df.Salary>25000).show()
#find the unique citys 
df.select("City").distint().show()
#remove duplicate record
df.dropDuplicate().show()
#find employee those age is above 25
df.select(df.Age>25).show()
#find all jaipur employee salary and name
df.filter(df.City=="Jaipur").show()
#find all employee salary above 25000 and age above 25
df.filter((df.Salary>25000) & (df.Age>25)).show()
#find all employee from delhi or mumbai
df.filter((df.City=="Delhi") or (df.City == "Mumbai")).show()
#remove all delhi employee
df.filter(df.City != "Delhi").show()





