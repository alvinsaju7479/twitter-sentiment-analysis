from pyspark.sql import SparkSession
from pyspark.sql.functions import col, udf
from pyspark.sql.types import StringType
import json
from textblob import TextBlob
import os
os.environ["JAVA_HOME"] = "/opt/homebrew/opt/openjdk@17"
#spark = SparkSession.builder.appName("TwitterSentiment").getOrCreate()
spark = SparkSession.builder \
    .appName("TwitterSentiment") \
    .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.1") \
    .getOrCreate()

def get_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    return "positive" if polarity > 0 else "negative"

sentiment_udf = udf(get_sentiment, StringType())

df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "twitter_topic") \
    .load()

df = df.selectExpr("CAST(value AS STRING)")

def extract_text(value):
    return json.loads(value)["text"]

extract_udf = udf(extract_text, StringType())

df = df.withColumn("text", extract_udf(col("value")))
df = df.withColumn("sentiment", sentiment_udf(col("text")))

query = df.select("text", "sentiment") \
    .writeStream \
    .outputMode("append") \
    .format("console") \
    .start()

query.awaitTermination()