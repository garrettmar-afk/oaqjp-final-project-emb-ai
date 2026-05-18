import requests

def emotion_detector(text_to_analyse):
    # This is the URL provided in the instructions
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    
    # These are the specific headers required for the Watson NLP service
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    
    # This is the input JSON format required
    myobj = { "raw_document": { "text": text_to_analyse } }
    
    # Sending the request
    response = requests.post(url, json=myobj, headers=header)
    
    # Returning the response text as requested in Step 1
    return response.text