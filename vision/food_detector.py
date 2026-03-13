import requests
import base64
from config.settings import OPENROUTER_API_KEY, MODEL_NAME, API_URL
from prompts.prompts import FOOD_DETECTION_PROMPT


def encode_image(path):

    with open(path,"rb") as f:
        return base64.b64encode(f.read()).decode()


def detect_food(image_path):

    image = encode_image(image_path)

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL_NAME,
        "messages":[
            {
                "role":"user",
                "content":[
                    {"type":"text","text":FOOD_DETECTION_PROMPT},
                    {
                        "type":"image_url",
                        "image_url":{
                            "url":f"data:image/jpeg;base64,{image}"
                        }
                    }
                ]
            }
        ]
    }

    response = requests.post(API_URL,headers=headers,json=payload)

    return response.json()