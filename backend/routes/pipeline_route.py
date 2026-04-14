from fastapi import APIRouter, BackgroundTasks
from fastapi.responses import StreamingResponse
from bson import ObjectId
from datetime import datetime
import subprocess
import asyncio
import json
import os

from db.mongp import projects, pipelines, pipelines_logs
from services.repo_service import clone_repo, clone_with_progress
from services.detection_service import detect_project_type
from services.pipeline_service import generat_pipeline
from services.ai_log_analyzer import analyze_logs
import asyncio
router = APIRouter()


from fastapi import APIRouter, BackgroundTasks
from bson import ObjectId
from datetime import datetime
import subprocess
import os
from db.mongp import projects, pipelines, pipelines_logs
from services.ai_log_analyzer import analyze_logs

router = APIRouter()

from fastapi import APIRouter, BackgroundTasks
from fastapi.responses import StreamingResponse
from bson import ObjectId
from datetime import datetime
import subprocess
import asyncio
import json
import os

from db.mongp import projects, pipelines, pipelines_logs
from services.repo_service import clone_repo, clone_with_progress
from services.detection_service import detect_project_type
from services.pipeline_service import generat_pipeline, get_dockerfile_content # Added import
from services.ai_log_analyzer import analyze_logs

router = APIRouter()

def execute_pipeline(project_id: str):
    pipeline = pipelines.find_one({"project_id": project_id})
    project = projects.find_one({"_id": ObjectId(project_id)})
    repo_path = f"temp_repos/{project['project_name']}"

    pipelines.update_one({"_id": pipeline["_id"]}, {"$set": {"status": "running"}})

    for stage in pipeline["stage"]:
        start_time = datetime.utcnow()
        pipelines.update_one(
            {"_id": pipeline["_id"], "stage.name": stage["name"]},
            {"$set": {"stage.$.status": "running"}}
        )
     
        # --- CD LOGIC: AUTO-GENERATE DOCKERFILE ---
        if stage["name"] == "Deploy":
            print(f"DEBUG: Deploying project at {repo_path}")
            dockerfile_path = os.path.join(repo_path, "Dockerfile")
            if not os.path.exists(dockerfile_path):
                content = get_dockerfile_content(pipeline.get("detected_type", {}).get("type"))
                if content:
                    with open(dockerfile_path, "w") as f:
                        f.write(content)

        # Command Execute
        process = subprocess.Popen(
            stage["cmd"],
            cwd=repo_path,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )

        output = ""
        for line in process.stdout:
            output += line
        process.wait()

        status = "success" if process.returncode == 0 else "failed"
        duration = (datetime.utcnow() - start_time).total_seconds()

        pipelines.update_one(
            {"_id": pipeline["_id"], "stage.name": stage["name"]},
            {"$set": {"stage.$.status": status}}
        )

        ai_result = analyze_logs(stage["name"], status, duration, output)

        pipelines_logs.insert_one({
            "project_id": project_id,
            "pipeline_id": str(pipeline["_id"]),
            "stage_name": stage["name"],
            "status": status,
            "logs": output,
            "ai_insights": ai_result,
            "duration": duration,
            "timestamp": datetime.utcnow()
        })

        if status == "failed":
            pipelines.update_one({"_id": pipeline["_id"]}, {"$set": {"status": "failed"}})
            return

    pipelines.update_one({"_id": pipeline["_id"]}, {"$set": {"status": "success"}})



# ... (detect_pipeline and other routes stay exactly as you wrote them)
# def execute_pipeline(project_id: str):

#     pipeline = pipelines.find_one({"project_id": project_id})
#     project = projects.find_one({"_id": ObjectId(project_id)})

#     repo_path = f"temp_repos/{project['project_name']}"

#     pipelines.update_one(
#         {"_id": pipeline["_id"]},
#         {"$set": {"status": "running"}}
#     )

#     for stage in pipeline["stage"]:

#         start_time = datetime.utcnow()

#         pipelines.update_one(
#             {"_id": pipeline["_id"], "stage.name": stage["name"]},
#             {"$set": {"stage.$.status": "running"}}
#         )

#         process = subprocess.Popen(
#             stage["cmd"],
#             cwd=repo_path,
#             shell=True,
#             stdout=subprocess.PIPE,
#             stderr=subprocess.STDOUT,
#             text=True
#         )

#         output = ""

#         for line in process.stdout:
#             output += line

#         process.wait()

#         duration = (datetime.utcnow() - start_time).total_seconds()

#         status = "success" if process.returncode == 0 else "failed"

#         pipelines.update_one(
#             {"_id": pipeline["_id"], "stage.name": stage["name"]},
#             {"$set": {"stage.$.status": status}}
#         )

#         ai_result = analyze_logs(stage["name"], status, duration, output)

#         log_doc = {
#             "project_id": project_id,
#             "pipeline_id": str(pipeline["_id"]),
#             "stage_name": stage["name"],
#             "status": status,
#             "logs": output,
#             "ai_insights": ai_result,
#             "start_time": start_time,
#             "end_time": datetime.utcnow(),
#             "duration": duration
#         }

#         pipelines_logs.insert_one(log_doc)

#         if status == "failed":
#             pipelines.update_one(
#                 {"_id": pipeline["_id"]},
#                 {"$set": {"status": "failed"}}
#             )
#             return

#     pipelines.update_one(
#         {"_id": pipeline["_id"]},
#         {"$set": {"status": "success"}}
#     )

@router.post("/pipeline/run/{project_id}")
def run_pipeline(project_id: str, bg: BackgroundTasks):
    pipeline = pipelines.find_one({"project_id": project_id})


    if not pipeline:
        return {"error": "Pipeline not found"}

    bg.add_task(execute_pipeline, project_id)

    return {"message": "Pipeline started"}

@router.post("/pipeline/detect/{project_id}")
def detect_pipeline(project_id: str):
    print("teri maa ki akh")

    existing_pipeline = pipelines.find_one({"project_id":project_id})
    if existing_pipeline:
        existing_pipeline["_id"] = str(existing_pipeline["_id"])
        return existing_pipeline

    project = projects.find_one({"_id": ObjectId(project_id)})

    if not project:
        return {"error": "Project not found"}

    repo_path = f"temp_repos/{project['project_name']}"

    if not os.path.exists(repo_path):
        return {"error": "Repo not cloned"}

    detected = detect_project_type(repo_path)

    stages = generat_pipeline(detected["type"], repo_path)


    pipeline = {
        "project_id": project_id,
        "stage": stages,
        "status": "created",
        "detected_type": detected
    }

    result = pipelines.insert_one(pipeline)

    pipeline["_id"] = str(result.inserted_id)

    return pipeline
    
# @router.post("/pipeline/detect/{project_id}")
# def detect_pipeline(project_id: str):

#     project = projects.find_one({"_id": ObjectId(project_id)})

#     if not project:
#         return {"error": "Project not found"}

#     project["_id"] = str(project["_id"])

#     print(project)
    # existing = pipelines.find_one({"project_id": project_id})
   
    # if existing:
    #     existing["_id"] = str(existing["_id"])
    #     return existing

    # repo_path = clone_repo(project["repo_url"], project["project_name"])
  
    # detected = detect_project_type(repo_path)

    

    # stages = generat_pipeline(detected["type"], repo_path)
   
    # pipeline = {
    #     "project_id": project_id,
    #     "stage": stages,
    #     "status": "created",
    #     "detected_type": detected
    # }

    # print("pipeline : ",pipeline)

    # result = pipelines.insert_one(pipeline)

    # pipeline["_id"] = str(result.inserted_id)

    # return pipeline

# @router.post("/pipeline/detect/{project_id}")
# def detect_pipeline(project_id):

#     project = projects.find_one({"_id":ObjectId(project_id)})

#     if not project:
#         return {"error": "Project not found"}

#     project["_id"] = str(project["_id"]) 

#     repo_path = clone_repo(project["repo_url"], project["project_name"])
#     project_type = detect_project_type(repo_path)

#     path = f"temp_repos/{project['project_name']}"
#     stages = generat_pipeline(project_type["type"], path)
#     pipeline = {
#         "project_id":str(project_id),
#         "stage": stages,
#         "status":"created",
#         "detected_type": project_type
#     }

#     # return pipeline

#     existing_pipeline = pipelines.find_one({"project_id":project_id})
#     if existing_pipeline:
#         existing_pipeline["_id"] = str(existing_pipeline["_id"])
#         return existing_pipeline
#     else:
#         result = pipelines.insert_one(pipeline)
#         pipeline["_id"] = str(result.inserted_id)
#         return pipeline




# @router.get("/pipeline/clone-progress")
# def clone_progress(repo_url: str, project_name: str):

#     return StreamingResponse(
#         clone_with_progress(repo_url, project_name),
#         media_type="text/event-stream"
#     )

# ======================= ye baad me laga lena 2 
# @router.get("/pipeline/clone-progress/{project_id}")
# async def clone_progress(project_id: str):
#     project = projects.find_one({"_id": ObjectId(project_id)})
#     repo_url = project["repo_url"]
#     project_name = project["project_name"]

#     async def event_generator():
#         projects.update_one({"_id": ObjectId(project_id)}, {"$set": {"clone_status": "cloning"}})
        
       
#         for chunk in clone_with_progress(repo_url, project_name):
#             yield chunk
#             await asyncio.sleep(0.01) 

#         projects.update_one({"_id": ObjectId(project_id)}, {
#             "$set": {
#                 "clone_status": "cloned",
#                 "clone_path": f"temp_repos/{project_name}",
#                 "last_cloned_at": datetime.utcnow()
#             }
#         })

#     return StreamingResponse(event_generator(), media_type="text/event-stream")

# =============================================
@router.get("/pipeline/clone-progress/{project_id}")
async def clone_progress(project_id: str):
    project = projects.find_one({"_id": ObjectId(project_id)})
    repo_url = project["repo_url"]
    project_name = project["project_name"]

    async def event_generator():
        try:
            # 1. Start status
            projects.update_one({"_id": ObjectId(project_id)}, {"$set": {"clone_status": "cloning"}})
            
            # 2. Progress loop
            # Check karo clone_with_progress generator hi return kare
            for chunk in clone_with_progress(repo_url, project_name):
                yield chunk
                await asyncio.sleep(0.01)

        except Exception as e:
            print(f"Error while cloning: {e}")
            yield "data:error\n\n"
        
        finally:
            # 3. YEH LINE PAKKA CHALEGI CHAHE KUCH BHI HO
            projects.update_one({"_id": ObjectId(project_id)}, {
                "$set": {
                    "clone_status": "cloned",
                    "clone_path": f"temp_repos/{project_name}",
                    "last_cloned_at": datetime.utcnow()
                }
            })
            print(f"Final DB Update Done for {project_id}")

    return StreamingResponse(event_generator(), media_type="text/event-stream")
@router.get("/pipeline/check-clone/{project_id}")
def check_clone(project_id: str):

    # path = f"temp_repos/{project_name}"
    project = projects.find_one({"_id":ObjectId(project_id)})

    return {"cloned": project.get("clone_status", "not_cloned")}


@router.get("/pipeline/{project_id}")
def get_pipeline(project_id:str):
    pipeline = pipelines.find_one({"project_id":str(project_id)})
    pipeline["_id"] = str(pipeline["_id"])
    print(pipeline)
    return pipeline


@router.get("/pipeline/logs/{pipeline_id}")
def get_pipeline_logs(pipeline_id:str):

    logs = list(
        pipelines_logs.find({"pipeline_id": pipeline_id})
    )

    for log in logs:
        log["_id"] = str(log["_id"])

    return logs

# stage name wise logs
@router.get("/pipeline/logs/{pipeline_id}/{stage_name}")
def get_stage_logs(pipeline_id:str, stage_name:str):
    log = pipelines_logs.find_one({
        "pipeline_id": str(pipeline_id),
        "stage_name": stage_name
    })

    if not log:
        return {"error":"Log not found"}
    
    return log

@router.post("/pipeline/clone/{project_id}")
def clone_project(project_id:str):
    project = projects.find_one({"_id":ObjectId(project_id)})
    if not project:
        return {"error":"Project not found"}

    project_name = project['project_name']
    repo_url = project['repo_url']    

    clone_path = f"temp_repos/{project_name}"

    if project.get("cloned_status") == "cloned":
        return {"status": "already_cloned"}
    
    projects.update_one({"_id":ObjectId(project_id)},
    {
        "$set": {
            "clone_status" : "clonning"
        }
    })

    # if os.path.exists(clone_path) and os.listdir(clone_path):
    #     return {
    #         "status": "already cloned",
    #         "path":clone_path
    #     }
    try:
        clone_repo(repo_url, project_name)
        # return {
        #     "status": "already cloned",
        #     "path":clone_path
        # }
        projects.update_one({"_id":ObjectId(project_id)},{
            "$set":{
                "clone_status":"cloned",
                "clone_path": clone_path,
                "last_cloned_at" : datetime.utcnow()
            }
        })

        return {"status":"cloned"}
    except Exception as e:

        projects.update_one({"_id":ObjectId(project_id)},{
            "$set":{"clone_status":"failed"}
        })
        return {
            "status":"error",
            "message":str(e)
        }
    
    
@router.get("/stream/{pipeline_id}")
async def stream_logs(pipeline_id:str):
          
    async def event_generator():
        print("STREAM STARTED", pipeline_id)
        last_count = 0
        print(pipeline_id)
        while True:

            logs = list(pipelines_logs.find(
                {"pipeline_id": pipeline_id},
                {"_id":0}
            ))
            
            if len(logs) > last_count:

                new_logs = logs[last_count:]
                print(new_logs)

                yield f"data: {json.dumps(new_logs)}\n\n"

                last_count = len(logs)

            await asyncio.sleep(2)

    return StreamingResponse(event_generator(), media_type="text/event-stream")
# Project select
#      ↓
# Detect Pipeline click
#      ↓
# Backend:
#    → repo clone (temp)
#    → AI detection service
#    → pipeline generator
#    → MongoDB save
#      ↓
# Frontend:
#    → show stages timeline
