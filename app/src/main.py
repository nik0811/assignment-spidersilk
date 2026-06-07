import os
import csv
import io
from datetime import datetime
from fastapi import FastAPI, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import boto3

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

S3_BUCKET = os.getenv("S3_BUCKET", "csv-processor-bucket")
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")


def get_s3_client():
    return boto3.client("s3", region_name=AWS_REGION)


def list_s3_files():
    try:
        s3 = get_s3_client()
        response = s3.list_objects_v2(Bucket=S3_BUCKET)
        files = []
        for obj in response.get("Contents", []):
            key = obj["Key"]
            parts = key.split("_", 2)
            original = parts[2] if len(parts) > 2 else key
            files.append({
                "filename": key,
                "original": original,
                "size": obj["Size"],
                "uploaded_at": obj["LastModified"].strftime("%Y-%m-%d %H:%M:%S")
            })
        files.sort(key=lambda x: x["uploaded_at"], reverse=True)
        return files
    except Exception as e:
        print(f"S3 list failed: {e}")
        return []


def parse_csv(content: str):
    rows = []
    reader = csv.reader(io.StringIO(content))
    for row in reader:
        if len(row) >= 3:
            rows.append({
                "product_id": row[0].strip(),
                "name": row[1].strip(),
                "price": row[2].strip()
            })
    return rows


def upload_to_s3(filename: str, content: str):
    try:
        s3 = get_s3_client()
        s3.put_object(Bucket=S3_BUCKET, Key=filename, Body=content.encode())
        return True
    except Exception as e:
        print(f"S3 upload failed: {e}")
        return False


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    files = list_s3_files()
    return templates.TemplateResponse("index.html", {
        "request": request,
        "files": files
    })


@app.post("/upload", response_class=HTMLResponse)
async def upload(request: Request, file: UploadFile):
    content = await file.read()
    content_str = content.decode("utf-8")
    
    rows = parse_csv(content_str)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{file.filename}"
    
    s3_uploaded = upload_to_s3(filename, content_str)
    
    return templates.TemplateResponse("result.html", {
        "request": request,
        "filename": file.filename,
        "rows": rows,
        "s3_uploaded": s3_uploaded
    })


@app.get("/files", response_class=HTMLResponse)
async def list_files(request: Request):
    files = list_s3_files()
    return templates.TemplateResponse("files.html", {
        "request": request,
        "files": files
    })


@app.get("/health")
async def health():
    return {"status": "ok"}
