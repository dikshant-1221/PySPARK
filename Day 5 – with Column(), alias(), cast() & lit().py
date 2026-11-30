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

#create AnnualSalary.
df.withColumn("AnnualSalary", col("Salary") * 12).show()
#create ₹5,000 bonus and add on new NewSalary column .
df.withColumn("BONUS", col("Salary")+lit(5000)).show()
#convert company to baxy
df.withColumn("Company",lit("Baxy")).show()
#convert age int to string
df.withColumn("Age",col("Age").cast("string")).show()
#rename employee name to name
df.withColumnRenamed("Name","EmployeeName").show()
#remove city column
df.drop("city").show()
#alias on annualsarla
df.withColumn("AnnualSalary", col("Salary") * 12).show()
#convert string to double
df.withColumn("Salary",col("Salary").cast("double")).show()
