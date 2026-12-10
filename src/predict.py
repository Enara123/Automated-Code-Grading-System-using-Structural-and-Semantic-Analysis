from src.preprocessing import preprocess_code
# GraphCodeBERT is loaded once, in feature_extraction, and shared from there
from src.feature_extraction import extract_features, tokenizer, graphcodebert
from src.model import prediction

def predict_grade(code: str, difficulty: str, trained_model, scaler, device):
    clean_code = preprocess_code(code)

    features = extract_features(clean_code, tokenizer, graphcodebert, device, difficulty)

    grade = prediction(features, trained_model, scaler, device)

    return grade
