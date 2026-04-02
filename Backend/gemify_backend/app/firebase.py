import firebase_admin
from firebase_admin import credentials, firestore

cred = credentials.Certificate("gemify-491906-1f46739ca908.json")
firebase_admin.initialize_app(cred)

db = firestore.client()
