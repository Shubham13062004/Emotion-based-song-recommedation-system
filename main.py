# Import necessary libraries
from transformers import pipeline
from textblob import TextBlob
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials


# Emotion detection using Hugging Face Transformers
def detect_emotion_advanced(text):
    # Load pre-trained model for emotion detection
    emotion_classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base")
    result = emotion_classifier(text)
    emotion = result[0]['label']
    return emotion.lower()


# Emotion detection using TextBlob (fallback)
def detect_emotion_basic(text):
    analysis = TextBlob(text)
    if analysis.sentiment.polarity > 0:
        return "happy"
    elif analysis.sentiment.polarity < 0:
        return "sad"
    else:
        return "neutral"


# Mapping emotions to genres
emotion_to_genre = {
    "happy": "pop",
    "sad": "classical",
    "neutral": "jazz",
    "angry": "rock",
    "surprise": "dance",
    "fear": "ambient",
    "love": "romance"
}

# Set up Spotify API
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id="2f9bc68d1d784df1838acd0c3c11a61a",  #Client ID using spotify for devs
    client_secret="d67e73ddc415456489c69506015bf0ad"  #Client Secret using spotify for devs
))


# Fetch songs from Spotify based on genre
def get_songs_by_genre(genre):
    results = sp.search(q=f"genre:{genre}", type="track", limit=5)
    songs = []
    for track in results['tracks']['items']:
        songs.append(f"{track['name']} by {track['artists'][0]['name']}")
    return songs


# Main function
def recommend_music():
    print("Welcome to the Emotion-Based Music Recommender!")
    user_input = input("How are you feeling today? Describe your emotions: ")

    try:
        # Attempt advanced emotion detection
        emotion = detect_emotion_advanced(user_input)
    except:
        # Fallback to basic detection
        emotion = detect_emotion_basic(user_input)

    # Map emotion to genre
    genre = emotion_to_genre.get(emotion, "pop")  # Default to 'pop' if no match
    print(f"\nDetected emotion: {emotion.capitalize()}. Recommending {genre} music...\n")

    # Fetch and display songs
    songs = get_songs_by_genre(genre)
    if songs:
        print("Here are some songs for you:")
        for idx, song in enumerate(songs, start=1):
            print(f"{idx}. {song}")
    else:
        print("Sorry, no songs found for the detected genre!")


# Run the program
if __name__ == "__main__":
    recommend_music()
