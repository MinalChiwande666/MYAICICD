from fastapi import APIRouter
from fastapi.responses import StreamingResponses
import asyncio, json
from pymongo import DESCENDING
import time
from db.mongp import pipelines_logs

router = APIRouter()
@router.get("/logs/stream/{pipeline_id}")
async def stream_logs(pipeline_id:str):
    async def event_stream():

        last_id = 0

        while True:
            query = {"pipeline_id":pipeline_id}
            data = list(
                pipelines_logs.find({"pipeline_id": pipeline_id}).sort("timestamp", 1)
            )

            if last_id:
                query["_id"] = {"$gt": last_id}
            
            logs = list(
                pipelines_logs.find(query).sort("_id", DESCENDING)
            )

            if logs:
                for log in reversed(logs):
                    last_id = log["_id"]

                    log["_id"] = str(log["_id"])

                    yield f"data: {json.dumps(logs, default=str)}\n\n"
            await asyncio.sleep(2)
        