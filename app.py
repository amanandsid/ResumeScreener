from fastapi import FastAPI,Request,HTTPException
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from resume_processor import resume_process

import os

app=FastAPI()

app.mount("/static",StaticFiles(directory="static"),name="static")

templates=Jinja2Templates(directory="templates")


class ResumeRequest(BaseModel):

    input_folder:str

    output_folder:str

    job_description:str


@app.get("/")
async def home(request:Request):

    return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={
        "title": "Resume Screening"
    }
)
    

@app.post("/analyze")
async def analyze(request:ResumeRequest):

    input_folder=request.input_folder
    output_folder=request.output_folder
    job_description=request.job_description

    try :
        output_file=resume_process(job_description,
                               input_folder,
                               output_folder)
        return JSONResponse({

        "message":"Analysis Completed please check output folder"
        })
    except FileNotFoundError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    


