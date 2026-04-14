from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from auth.route import router as gitroute
from routes.repos import router as repoRouter
from routes.project import router as projectRouter
from routes.pipeline_route import router as pipelineRouter
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
app.include_router(gitroute)
app.include_router(repoRouter)
app.include_router(projectRouter)
app.include_router(pipelineRouter)
@app.get("/")
def home():
    return {"message": "AI CI/CD Backend Running"}