from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client["aicicd"]    
users = db["users"]
projects = db["projects"]
pipelines = db["pipeline"]
pipelines_logs = db["pipelines_logs"]