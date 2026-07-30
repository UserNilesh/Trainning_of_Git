from pyspark.sql import *
from pyspark.sql.types import *
from pyspark.sql.functions import *

spark = SparkSession.builder.master('local[*]').appName("Test").getOrCreate()

Df_schema = StructType([StructField('Customer_id',IntegerType(),True),StructField('Name',StringType(),False),StructField('Age',StringType(),False),StructField('Gender',StringType(),False),StructField('Country',StringType(),False)])

df = spark.read.format("csv").option("header","true").schema(Df_schema).load(r"D:\datasets\A_my_dataset\Customers1.txt")
df.show()
print(f'The count is {df.count()}')