# 🚀 Real-Time Twitter Sentiment Analysis

## 📌 Overview

This project implements a real-time data pipeline that ingests streaming text data, processes it using Apache Spark, and performs sentiment analysis in real-time.

The system simulates Twitter data and classifies each message as **positive** or **negative** using natural language processing techniques.

---

## 🧠 Architecture

Producer → Kafka → Spark Streaming → Sentiment Analysis → Console Output

---

## 🛠️ Tech Stack

* Python
* Apache Kafka
* Apache Spark (PySpark)
* TextBlob (NLP)
* Streamlit (optional for dashboard)

---

## ⚙️ Features

* Real-time data streaming pipeline
* Kafka-based message ingestion
* Spark Structured Streaming processing
* Sentiment classification (positive/negative)
* Scalable architecture design

---

## 📂 Project Structure

```
twitter-sentiment-analysis/
│
├── producer.py        # Sends streaming data to Kafka
├── consumer.py        # Processes data using Spark
├── requirements.txt   # Python dependencies
├── README.md          # Project documentation
```

---

## ▶️ How to Run

### 1. Start Kafka

```bash
brew services start kafka
```

### 2. Create Kafka Topic

```bash
/opt/homebrew/opt/kafka/bin/kafka-topics --create \
--topic twitter_topic \
--bootstrap-server localhost:9092
```

### 3. Run Consumer (Spark Streaming)

```bash
python3 consumer.py
```

### 4. Run Producer (Data Generator)

```bash
python3 producer.py
```

---

## 📊 Sample Output

```
+------------------------------+----------+
| text                         | sentiment|
+------------------------------+----------+
| I love AI and data science!  | positive |
| Worst service ever           | negative |
```

---

## 🔥 Future Improvements

* Integrate real Twitter API for live data
* Build real-time dashboard using Streamlit
* Store results in database (MongoDB/PostgreSQL)
* Deploy pipeline using Docker and AWS

---

## 💼 Resume Highlight

Built a real-time streaming data pipeline using Apache Kafka and Apache Spark to process continuous data and perform sentiment analysis, demonstrating data engineering and distributed system skills.

---

## 👨‍💻 Author

Alvin Saju
MSc Big Data Management & Analytics

---
