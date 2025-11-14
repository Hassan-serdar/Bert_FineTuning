# Bert_FineTuning

#  Phishing URL Classifier API  
A FastAPI-based web service for classifying URLs as **Safe** or **Not Safe**, powered by a fine-tuned BERT model.

---

##  Overview
This project provides a REST API that predicts whether a given URL is potentially malicious (phishing) or safe.  
It uses a fine-tuned transformer model to classify URLs based on learned patterns.

---

##  Model
- Architecture: **BERT (Fine-tuned)**
- Task: **Binary Classification**
- Outputs:
  - `Safe`
  - `Not Safe`
- Frameworks:
  - PyTorch
  - HuggingFace Transformers

The model returns:
- Predicted label  
- Confidence score  
- Probability for each class  

---

##  Technologies Used
- Python
- FastAPI
- Transformers (HuggingFace)
- PyTorch
- SciPy
git clone https://github.com/<your-username>/Bert_FineTuning.git
cd Bert_FineTuning
