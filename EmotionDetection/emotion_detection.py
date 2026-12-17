	
import requests,json  # Import the requests library to handle HTTP requests

def emotion_detector(text_to_analyse):  # Define a function named emotion_detector that takes a string input (text_to_analyse)
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'  # URL of the emotion detection service
    myobj = { "raw_document": { "text": text_to_analyse } }  # Create a dictionary with the text detect emotion
    header ={"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}  # Set the headers required for the API request
    response = requests.post(url, json = myobj, headers=header)  # Send a POST request to the API with the text and headers
    print(response.status_code)
    if response.status_code == 400:
        return {'anger':None,'disgust':None,'fear':None,'joy':None,'sadness':None,'dominant_emotion':None}

        return formate_response(response.text)  # Return the response text from the API
   
        
def formate_response(data):
    formatedResponse=json.loads(data)
    source=formatedResponse['emotionPredictions'][0]['emotion']
    dominant_emotion = max(source, key=source.get) if source else None
    formatted_emotions={
        "anger": source['anger'],
        "disgust": source['disgust'],
        "fear": source['fear'],
        "joy": source['joy'],
        "sadness": source['sadness'],
        "dominant_emotion": dominant_emotion
    }
    return formatted_emotions


