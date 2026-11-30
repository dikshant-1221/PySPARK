#1.withColumn()
#2.alias()
#3.cast()
#4.lit()
#5.Column rename – withColumnRenamed()
#6.Column drop – drop()

from pyspark.sql.functions import col, lit

data = [
    ("Rahul", 24, "Jaipur", 25000),
    ("Aman", 26, "Delhi", 30000),
    ("Rohit", 23, "Gurgaon", 22000),
    ("Priya", 25, "Jaipur", 28000)
]

columns = ["Name", "Age", "City", "Salary"]

df = spark.createDataFrame(data, columns)

from pyspark.sql.functions import col, lit

data = [
    ("Rahul", 24, "Jaipur", 25000),
    ("Aman", 26, "Delhi", 30000),
    ("Rohit", 23, "Gurgaon", 22000),
    ("Priya", 25, "Jaipur", 28000)
]

columns = ["Name", "Age", "City", "Salary"]

df = spark.createDataFrame(data, columns)

#AnnualSalary naam ka column create karo.
df.withColumn("AnnualSalary", col("Salary") * 12).show()
#Salary mein ₹5,000 bonus add karke NewSalary column banao.
df.withColumn("BONUS", col("Salary")+lit(5000)).show()
#Sabhi employees mein Company = Baxy add karo.
df.withColumn("Company",lit("Baxy")).show()
#Age ko String mein convert karo.
df.withColumn("Age",col("Age").cast("string")).show()
#Name ko EmployeeName rename karo.
df.withColumnRenamed("Name","EmployeeName").show()
#City column remove karo.
df.drop("city").show()
#Annual Salary ko Annual_Income alias do.
df.withColumn("AnnualSalary", col("Salary") * 12).show()
#Salary ko Double datatype mein convert karo.
df.withColumn("Salary",col("Salary").cast("double")).show()
