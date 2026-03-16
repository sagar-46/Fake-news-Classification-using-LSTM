
# 📰 Fake News Classification System (Deep Learning + NLP)

## 📌 Project Overview
The **Fake News Classification System** is an end-to-end **Natural Language Processing (NLP) and Deep Learning application** that classifies news articles as **Fake** or **Real**.

The system uses a **Long Short-Term Memory (LSTM) neural network** to learn sequential patterns in textual data and detect misleading information.  
A **Streamlit web application** enables users to input news text and instantly receive a prediction.

---



## 🛠 Tech Stack

- **Programming Language:** Python  
- **Libraries:** NumPy, Pandas, Scikit-learn  
- **Deep Learning:** TensorFlow / Keras  
- **NLP:** Tokenization, Padding, Text Preprocessing  
- **Model:** LSTM (Long Short-Term Memory)  
- **Visualization:** Matplotlib, Seaborn  
- **Web Framework:** Streamlit  

---

## ⚙️ System Workflow

1. Data collection from labeled fake and real news datasets  
2. Text preprocessing (lowercasing, cleaning, removing punctuation)  
3. Tokenization and vocabulary creation  
4. Sequence padding for fixed input length  
5. Training an LSTM neural network  
6. Evaluating the model using accuracy and classification metrics  
7. Deploying the trained model using Streamlit  

---

## 🧠 Model Architecture

Input Layer  
↓  
Embedding Layer  
↓  
LSTM Layer  
↓  
Dropout Layer  
↓  
Dense Layer  
↓  
Sigmoid Activation  

**Output:**

- `0 → Real News`
- `1 → Fake News`

---

## 📊 Dataset

The dataset contains labeled news articles.

Typical dataset fields:

| Column | Description |
|------|-------------|
| title | Headline of the news |
| label | Fake or Real |

Preprocessing techniques applied:

- Stopword removal  
- Tokenization  
- Padding sequences  
- Vocabulary limitation  

---


