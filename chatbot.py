import json
import os
from rapidfuzz import fuzz

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, "car_data.json")

with open(file_path, "r", encoding="utf-8") as file:
    car_data = json.load(file)

def normalize(text):
    return text.lower().replace("ة", "ه").replace("ى", "ي")


def find_best_match(user_input):

    user_input = normalize(user_input)

    best_match = None
    best_score = 0

    for key in car_data:

        key_norm = normalize(key)

        score = fuzz.token_set_ratio(user_input, key_norm)

        if score > best_score:
            best_score = score
            best_match = key

    return best_match, best_score


def get_car_response(user_input):

    match, score = find_best_match(user_input)

    if match and score >= 60:

        data = car_data[match]

        return {
            "problem": data["problem"],
            "danger": data["danger"],
            "solution": data["solution"],
            "confidence": round(score, 2),
            "response": f"المشكلة: {data['problem']} - الحل: {data['solution']}"
        }

    return {
        "problem": "غير محدد",
        "danger": "غير معروف",
        "solution": "يفضل فحص السيارة عند ميكانيكي مختص مع شرح الأعراض بالتفصيل",
        "confidence": 0,
        "response": "من خلال وصفك، المشكلة قد تكون مرتبطة بعدة أسباب محتملة مثل نظام الوقود أو الكهرباء أو التبريد."
    }