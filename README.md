# 🎵 Emotion-Based Song Recommender

An AI-powered music recommendation system that detects user emotions from text input and generates personalized song recommendations using the Spotify API.

Built using Python, TensorFlow, Streamlit, and NLP-based emotion classification.

---

## 🚀 Features

- Detects emotions from typed text input
- Multi-class emotion classification (6 emotion categories)
- Generates real-time Spotify song recommendations
- Interactive Streamlit web interface
- End-to-end pipeline from emotion detection to playlist generation
- Handles diverse real-world writing styles and user inputs

---

## 🧠 Emotion Categories

The model predicts emotions across multiple categories such as:

- Happy
- Sad
- Angry
- Fear
- Love
- Surprise

---

## ⚙️ Tech Stack

### Languages & Frameworks
- Python
- Streamlit
- TensorFlow
- Pandas
- NumPy

### APIs & NLP
- Spotify API
- NLP preprocessing pipeline
- Deep learning-based text classification

### Machine Learning
- Multi-class emotion classifier
- Text vectorization and preprocessing
- Real-time inference system

---

## 🎧 How It Works

1. User enters text describing their mood
2. Text is cleaned and preprocessed
3. TensorFlow emotion classifier predicts emotion category
4. Matching songs are fetched using Spotify API
5. Recommended tracks are displayed instantly

---

## 📂 Project Structure

```bash
project/
│
├── app.py
├── model/
├── data/
├── emotion_classifier.py
├── spotify_recommender.py
├── requirements.txt
└── README.md
