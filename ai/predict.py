from ai.model import load_model

model = load_model()

def predict_skin_disease(image_path):
    # Demo output (giả lập AI)
    return [
        {"disease": "Viêm da tiếp xúc", "confidence": 0.75},
        {"disease": "Nấm da", "confidence": 0.15},
        {"disease": "Vảy nến", "confidence": 0.10}
    ]
