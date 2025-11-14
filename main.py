import torch
from fastapi import FastAPI
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from scipy.special import softmax

app = FastAPI(
    title="Phishing Site Classifier API",
    description="API to classify URLs as Safe or Not Safe."
)

MODEL_PATH = "."

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)

model.to(device)
model.eval()

print("Ready")


class TextInput(BaseModel):
    text: str 

def classify_text(text_input):
    inputs = tokenizer(text_input, return_tensors="pt", truncation=True, padding=True).to(device) 
    
    with torch.no_grad():
        outputs = model(**inputs)

    logits = outputs.logits
    probs = softmax(logits.cpu().numpy(), axis=-1)[0]
    
    predicted_class_id = probs.argmax()
    
    predicted_label = model.config.id2label[predicted_class_id]
    
    confidence = probs.max()

    return {
        "label": predicted_label,
        "confidence": f"{confidence*100:.2f}%",
        "probabilities": {
            model.config.id2label[0]: f"{probs[0]*100:.2f}%",
            model.config.id2label[1]: f"{probs[1]*100:.2f}%"
        }
    }


@app.post("/classify/")
async def handle_classification(item: TextInput):
    result = classify_text(item.text)
    return result