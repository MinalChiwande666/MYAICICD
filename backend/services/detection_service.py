# AI Logic
import os
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = os.path.join(BASE_DIR, "ml", "model.pkl")

model = joblib.load(model_path)

# def extract_features(repo_path):
#     files = os.listdir(repo_path)

#     return [[
#         int("package.json" in files),
#         int("requirements.txt" in files),
#         int("pom.xml" in files),
#         int("Dockerfile" in files),
#     ]]

def extract_features(repo_path):

    # all_files = []

    # for root, dirs, files in os.walk(repo_path):
    #     for f in files:
    #         all_files.append(f)
    # print(all_files)
    print("repo list dir : ",os.listdir(repo_path))
    files = os.listdir(repo_path)
    files = [f for f in files if f != ".git"]
    return [[
        int("package.json" in files),
        int("requirements.txt" in files),
        int("pom.xml" in files),
        int("Dockerfile" in files),
    ]]


def detect_project_type(repo_path):

    features = extract_features(repo_path)
    print(features)
    proba = model.predict_proba(features)

    prediction = model.predict(features)[0]
    

    # return prediction
    return {
    "type": prediction,
    "confidence": proba.max()
        }
# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# repo_path = os.path.join(BASE_DIR, "temp_repos", "MinalChiwande666", "blog_api")

# print(detect_project_type(repo_path))



    # files = os.listdir(repo_path)

    # if "package.json" in files:
    #     return "node"
    
    # if "requirements.txt" in files:
    #     return "python"
    
    # if "pom.xml" in files:
    #     return "java"
    
    # return "unknown"