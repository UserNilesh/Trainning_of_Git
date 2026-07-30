from pyspark.sql import *
from pyspark.sql.functions import *

spark = SparkSession.builder.master('local[*]').appName('OrderData').getOrCreate()

OrderDF = spark.read.format('csv').option('inferSchema','true').option('header','true').load(r"D:\datasets\A_my_dataset\Orders1.txt")
OrderDF.show()

OrderDF.printSchema()
OrderDF.schema()