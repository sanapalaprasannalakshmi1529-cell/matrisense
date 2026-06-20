import joblib
from sklearn.preprocessing import LabelEncoder
import sklearn

old_encoder = joblib.load("label_encoder.pkl")
new_encoder = LabelEncoder()
new_encoder.classes_ = old_encoder.classes_
joblib.dump(new_encoder, "label_encoder.pkl")
print("✅ Label encoder re-saved!")
print("sklearn version:", sklearn.__version__)
