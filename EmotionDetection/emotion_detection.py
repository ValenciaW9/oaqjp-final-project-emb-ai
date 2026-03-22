"""
Emotion Detection module using Watson NLP Emotion Predict API.
"""
import json
import requests


def emotion_detector(text_to_analyze):
    """
    Analyze the emotion of the given text using Watson NLP Emotion Predict API.

    Args:
        text_to_analyze (str): The text to analyze for emotions.

    Returns:
        dict: Scores for anger, disgust, fear, joy, sadness, and dominant_emotion.
              Returns None values if input is blank or server returns 400.
    """
    url = (
        "https://sn-watson-emotion.labs.skills.network"
        "/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    input_json = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(url, json=input_json, headers=headers, timeout=10)
    if response.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }
    response_dict = json.loads(response.text)
    emotions = response_dict["emotionPredictions"][0]["emotion"]
    emotion_scores = {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"],
    }
    dominant_emotion = max(emotion_scores, key=emotion_scores.get)
    return {**emotion_scores, "dominant_emotion": dominant_emotion}
