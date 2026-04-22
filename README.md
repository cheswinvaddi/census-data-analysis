# 📊 India Census Data Analysis & API Project

## 🚀 Overview

This project demonstrates an end-to-end data pipeline using Python, PostgreSQL, and Flask.

It involves cleaning raw census data, storing it in a relational database, performing SQL analysis, and exposing insights through a REST API.

---

## 🧰 Tech Stack

* Python (Pandas)
* PostgreSQL
* Flask API

---

## 📁 Project Structure

* `data/` → cleaned dataset
* `python/` → data processing & API
* `sql/` → analysis queries

---

## 🔧 Steps Performed

### 1. Data Cleaning

* Removed unnecessary columns
* Standardized text fields
* Created metrics:

  * Literacy Rate
  * Sex Ratio
  * Work Participation Rate

### 2. Database Design

* Created PostgreSQL database (`census_db`)
* Designed table schema
* Imported cleaned data

### 3. SQL Analysis

* Top districts by literacy
* State-wise population
* Average literacy per state

### 4. API Development

* Built REST API using Flask
* Endpoint:

  * `/top-districts` → returns top 10 districts by literacy

---

## ▶️ How to Run

### 1. Install dependencies

pip install -r requirements.txt

### 2. Run data cleaning

python python/start.py

### 3. Start API

python python/app.py

### 4. Open in browser

http://127.0.0.1:5000/top-districts

---

## 📌 Key Learnings

* Data preprocessing using Pandas
* Handling real-world dataset issues
* Database integration with PostgreSQL
* Building APIs using Flask
* End-to-end data pipeline development

---

## 📊 Output Example

Returns JSON data of top districts by literacy rate.

---

## 👨‍💻 Author
CHESWIN VADDI
