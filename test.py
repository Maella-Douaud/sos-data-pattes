# Use a pipeline as a high-level helper
from transformers import pipeline

pipe = pipeline("text-classification", model="abilfad/sentiment-binary-dicoding", from_tf=True)