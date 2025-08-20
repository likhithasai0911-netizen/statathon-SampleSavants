from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

app = FastAPI()
data = pd.read_csv("nss_demo.csv")

@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <h1>NSS Demo API</h1>
    <p>Go to <a href='/docs'>API Docs</a> to explore the endpoints.</p>
    """

@app.get("/data")
async def get_data():
    return JSONResponse(content=data.to_dict(orient="records"))

@app.get("/summary")
async def get_summary():
    return JSONResponse(content=data.describe(include="all").to_dict())

@app.get("/plot/histogram")
async def histogram():
    plt.figure(figsize=(8, 6))
    data.select_dtypes(include='number').hist(figsize=(10, 8))
    plt.tight_layout()
    path = "histogram.png"
    plt.savefig(path)
    plt.close()
    return FileResponse(path)

@app.get("/plot/correlation")
async def correlation():
    plt.figure(figsize=(8, 6))
    sns.heatmap(data.corr(numeric_only=True), annot=True, cmap="coolwarm")
    path = "correlation.png"
    plt.savefig(path)
    plt.close()
    return FileResponse(path)

@app.get("/plot/bar/{column}")
async def bar_plot(column: str):
    if column not in data.columns:
        return JSONResponse(content={"error": "Column not found"}, status_code=400)
    plt.figure(figsize=(8, 6))
    data[column].value_counts().plot(kind="bar")
    plt.title(f"Bar Plot of {column}")
    path = f"bar_{column}.png"
    plt.savefig(path)
    plt.close()
    return FileResponse(path)