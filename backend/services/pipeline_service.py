import os
import json

def get_dockerfile_content(project_type):
    if project_type == "node":
        return "FROM node:18-slim\nWORKDIR /app\nCOPY package*.json ./\nRUN npm install\nCOPY . .\nEXPOSE 3000\nCMD [\"npm\", \"start\"]"
    elif project_type == "python":
        return "FROM python:3.10-slim\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install --no-cache-dir -r requirements.txt\nCOPY . .\nEXPOSE 8000\nCMD [\"python\", \"main.py\"]"
    return None

def generat_pipeline(project_type, repo_path):
    print("Checking stages")
    stages = []
    project_name = os.path.basename(repo_path).lower().replace(" ", "_")
    port = 3000 # default

    # 1. CI Stages: Node ke liye
    if project_type == "node":
        port = 3000
        stages.append({"name": "Install", "cmd": "npm install", "status": "pending"})
        # Package.json check for scripts
        pkg_path = os.path.join(repo_path, "package.json")
        if os.path.exists(pkg_path):
            with open(pkg_path) as f:
                pkg = json.load(f)
            scripts = pkg.get("scripts", {})
            if "test" in scripts:
                stages.append({"name": "Test", "cmd": "npm test -- --watchAll=false --passWithNoTests", "status": "pending"})
            if "build" in scripts:
                stages.append({"name": "Build", "cmd": "npm run build", "status": "pending"})

    # 2. CI Stages: Python ke liye
    elif project_type == "python":
        port = 8000
        stages.append({"name": "Install", "cmd": "pip install -r requirements.txt", "status": "pending"})
        stages.append({"name": "Lint", "cmd": "flake8 . || true", "status": "pending"})

    
    deploy_cmd = (
        f"docker stop {project_name}-cont || true && "
        f"docker rm {project_name}-cont || true && "
        f"docker build -t {project_name}-img . && "
        f"docker run -d --name {project_name}-cont -p {port}:{port} {project_name}-img"
    )
    
    stages.append({"name": "Deploy", "cmd": deploy_cmd, "status": "pending"})
    print(stages)
    return stages
  

# import os
# import json

# def get_dockerfile_content(project_type):
#     """Agar project me Dockerfile nahi mili, toh ye generate hogi."""
#     if project_type == "node":
#         return "FROM node:18-slim\nWORKDIR /app\nCOPY package*.json ./\nRUN npm install\nCOPY . .\nEXPOSE 3000\nCMD [\"npm\", \"start\"]"
#     elif project_type == "python":
#         return "FROM python:3.10-slim\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install --no-cache-dir -r requirements.txt\nCOPY . .\nEXPOSE 8000\nCMD [\"python\", \"main.py\"]"
#     return None

# def generat_pipeline(project_type, repo_path):
#     stages = []
#     project_name = os.path.basename(repo_path).lower().replace(" ", "_")
#     port = 3000 if project_type == "node" else 8000
#     if project_type == "node":
#         port = 3000
#         pkg_path = os.path.join(repo_path, "package.json")
#         if os.path.exists(pkg_path):
#             with open(pkg_path) as f:
#                 pkg = json.load(f)
#             scripts = pkg.get("scripts", {})
#             stages.append({"name":"Install", "cmd":"npm install", "status":"pending"})
#             if "test" in scripts:
#                 stages.append({"name": "Test", "cmd":"npm test -- --watchAll=false --passWithNoTests", "status":"pending"})
#             if "build" in scripts:
#                 stages.append({"name":"Build", "cmd":"npm run build", "status":"pending"})

#     elif project_type == "python":
#         port = 8000
#         stages.append({"name":"Install", "cmd":"pip install -r requirements.txt", "status":"pending"})
#         stages.append({"name": "Lint", "cmd": "flake8 . || true", "status": "pending"})

    
#     deploy_cmd = (
#         f"docker stop {project_name}-cont || true && "
#         f"docker rm {project_name}-cont || true && "
#         f"docker build -t {project_name}-img . && "
#         f"docker run -d --name {project_name}-cont -p {port}:{port} {project_name}-img"
#     )
#     stages.append({"name": "Deploy", "cmd": deploy_cmd, "status": "pending"})

#     print("in pipeline service : ",stages)
       
#     return stages
# def generat_pipeline(project_type, repo_path):

#     stages = []
#     project_name = os.path.basename(repo_path).lower().replace(" ", "_")
#     if project_type == "node":
#         pkg_path = os.path.join(repo_path, "package.json")

#         if os.path.exists(pkg_path):
#             with open(pkg_path) as f:
#                 pkg = json.load(f)
#             scripts = pkg.get("scripts", {})

#             stages.append({
#                 "name":"Install",
#                 "cmd":"npm install",
#                 "status":"pending"
#             })

#             if "lint" in scripts:
#                 stages.append({
#                     "name":"Lint",
#                     "cmd":"npm run lint",
#                     "status":"pending"
#                 })
#             if "test" in scripts:
#                 stages.append({
#                     "name": "Test",
#                     "cmd":"npm test -- --watchAll=false --passWithNoTests",
#                     "status":"pending"
#                 })

#             if "build" in scripts:
#                 stages.append({
#                     "name":"Build",
#                     "cmd":"npm run build",
#                     "status":"pending"
#                 })
#         deploy_cmd = (
#         f"docker stop {project_name}-cont || true && "
#         f"docker rm {project_name}-cont || true && "
#         f"docker build -t {project_name}-img . && "
#         f"docker run -d --name {project_name}-cont -p 3000:3000 {project_name}-img"
#        )
#         stages.append({"name": "Deploy", "cmd": deploy_cmd, "status": "pending"})
#         # port = 3000
       
#     return stages



    # if project_type == "node":
    #     return [
    #         {"name": "Install", "cmd":"npm install", "status":"pending"},
    #         {"name": "Test", "cmd": "npm test", "status": "pending"},
    #         {"name": "Build", "cmd": "npm run build", "status": "pending"},
    #     ]
    
    # if project_type == "python":
    #     return [
    #         {"name":"Install", "cmd":"pip install -r requirements.txt", "status":"pending"},
    #         {"name": "Lint", "cmd": "flake8 .", "status": "pending"},
    #         {"name": "Test", "cmd": "pytest", "status": "pending"},
    #         {"name": "Build", "cmd": "python -m build", "status": "pending"},
    #     ]
    
    # return []


#     flake8 .
# ✔ Purpose:
# Code quality check:

# syntax issues

# unused imports

# PEP8 violations

# python -m build
# ✔ Purpose:
# package generate hota hai

# .whl / .tar.gz

# 🏭 Real CI/CD:
# Deployment always build artifact se hota hai — source se nahi.

# 🎤 Presentation line:
# “We generate a deployable artifact in the build stage.”