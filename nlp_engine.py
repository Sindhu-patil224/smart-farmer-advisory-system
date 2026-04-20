from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Intent-based questions (English only for matching)
questions = [
    "tomato leaf disease",
    "rice pest problem",
    "best fertilizer for wheat",
    "soil health improvement",
    "banana irrigation schedule",
    "cotton pest control",
    "crop protection during rain",
    "increase crop yield"
]

# Answers in both languages
answers = [
    {
        "en": "Tomato leaf diseases are caused by fungal or bacterial infections. Remove infected leaves, spray neem oil weekly, and maintain proper spacing.",
        "kn": "ಟೊಮೇಟೊ ಎಲೆ ರೋಗಗಳು ಶಿಲೀಂಧ್ರ ಅಥವಾ ಬ್ಯಾಕ್ಟೀರಿಯಾ ಸೋಂಕಿನಿಂದ ಉಂಟಾಗುತ್ತವೆ. ಸೋಂಕಿತ ಎಲೆಗಳನ್ನು ತೆಗೆದುಹಾಕಿ, ನೀಮ್ ಎಣ್ಣೆ ಸಿಂಪಡಿಸಿ ಮತ್ತು ಸರಿಯಾದ ಅಂತರ ಕಾಯ್ದುಕೊಳ್ಳಿ."
    },
    {
        "en": "Rice pests attack crops at early stages. Avoid stagnant water and apply pesticides only when pest levels are high.",
        "kn": "ಅಕ್ಕಿ ಬೆಳೆಯಲ್ಲಿ ಕೀಟಗಳ ಆಕ್ರಮಣ ಆರಂಭಿಕ ಹಂತದಲ್ಲಿ ಕಂಡುಬರುತ್ತದೆ. ನೀರು ನಿಲ್ಲದಂತೆ ನೋಡಿಕೊಳ್ಳಿ ಮತ್ತು ಅಗತ್ಯವಿದ್ದಾಗ ಮಾತ್ರ ಔಷಧಿ ಬಳಸಿ."
    },
    {
        "en": "Wheat requires balanced nutrients. Apply nitrogen early and phosphorus and potassium based on soil testing.",
        "kn": "ಗೋಧಿ ಬೆಳೆಗೆ ಸಮತೋಲನ ಪೋಷಕಾಂಶಗಳು ಅಗತ್ಯ. ಪ್ರಾರಂಭಿಕ ಹಂತದಲ್ಲಿ ನೈಟ್ರೋಜನ್ ಮತ್ತು ಮಣ್ಣಿನ ಪರೀಕ್ಷೆಯ ಆಧಾರದ ಮೇಲೆ ಫಾಸ್ಫರಸ್ ಮತ್ತು ಪೊಟಾಶ್ ಬಳಸಿ."
    },
    {
        "en": "Healthy soil improves yield. Conduct soil testing yearly and add organic manure regularly.",
        "kn": "ಆರೋಗ್ಯಕರ ಮಣ್ಣು ಉತ್ತಮ ಉತ್ಪಾದನೆಗೆ ಸಹಾಯಕ. ವರ್ಷಕ್ಕೆ ಒಂದು ಬಾರಿ ಮಣ್ಣಿನ ಪರೀಕ್ಷೆ ಮಾಡಿ ಮತ್ತು ಸಾವಯವ ಗೊಬ್ಬರ ಬಳಸಿ."
    },
    {
        "en": "Banana requires irrigation every 7 to 10 days. Avoid waterlogging and use mulching.",
        "kn": "ಬಾಳೆ ಬೆಳೆಗೆ ಪ್ರತಿ 7–10 ದಿನಗಳಿಗೆ ನೀರಾವರಿ ಅಗತ್ಯ. ನೀರು ನಿಲ್ಲದಂತೆ ನೋಡಿಕೊಳ್ಳಿ ಮತ್ತು ಮಲ್ಚಿಂಗ್ ಬಳಸಿ."
    },
    {
        "en": "Cotton pests like bollworms reduce yield. Use pheromone traps and integrated pest management.",
        "kn": "ಹತ್ತಿ ಬೆಳೆಯಲ್ಲಿ ಬೋಲ್ ವರ್ಮ್ ಕೀಟಗಳು ಉತ್ಪಾದನೆ ಕಡಿಮೆ ಮಾಡುತ್ತವೆ. ಫೆರೊಮೋನ್ ಉಗುರುಗಳು ಮತ್ತು ಸಮಗ್ರ ಕೀಟ ನಿರ್ವಹಣೆ ಬಳಸಿ."
    },
    {
        "en": "Ensure proper drainage during heavy rain to protect crops and avoid excess fertilizer use.",
        "kn": "ಭಾರಿ ಮಳೆಯಲ್ಲಿ ಸರಿಯಾದ ನೀರು ಹರಿವಿನ ವ್ಯವಸ್ಥೆ ಮಾಡಿ ಮತ್ತು ಹೆಚ್ಚುವರಿ ಗೊಬ್ಬರ ಬಳಕೆಯನ್ನು ತಪ್ಪಿಸಿ."
    },
    {
        "en": "To increase crop yield, follow good farming practices, timely irrigation, and pest control.",
        "kn": "ಬೆಳೆ ಉತ್ಪಾದನೆ ಹೆಚ್ಚಿಸಲು ಉತ್ತಮ ಕೃಷಿ ಕ್ರಮಗಳು, ಸಮಯಕ್ಕೆ ಸರಿಯಾದ ನೀರಾವರಿ ಮತ್ತು ಕೀಟ ನಿಯಂತ್ರಣ ಅನುಸರಿಸಿ."
    }
]

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

def get_answer(user_query, language):
    user_vector = vectorizer.transform([user_query])
    similarity_scores = cosine_similarity(user_vector, question_vectors)

    best_index = similarity_scores.argmax()
    best_score = similarity_scores[0][best_index]

    if best_score > 0.3:
        return answers[best_index][language]
    else:
        return (
            "This question requires expert guidance. Please consult a local agriculture officer."
            if language == "en"
            else
            "ಈ ಪ್ರಶ್ನೆಗೆ ತಜ್ಞರ ಸಲಹೆ ಅಗತ್ಯವಿದೆ. ದಯವಿಟ್ಟು ಸ್ಥಳೀಯ ಕೃಷಿ ಅಧಿಕಾರಿಯನ್ನು ಸಂಪರ್ಕಿಸಿ."
        )
