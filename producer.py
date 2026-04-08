from kafka import KafkaProducer
import json
import time

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

tweets = [
    "I love AI and data science!",
    "This is terrible and frustrating",
    "Amazing experience with this product",
    "Worst service ever"
]

while True:
    for tweet in tweets:
        producer.send('twitter_topic', {"text": tweet})
        print("Sent:", tweet)
        time.sleep(2)