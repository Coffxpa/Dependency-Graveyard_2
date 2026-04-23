from fastapi import FastAPI, UploadFile, File
from services.parser import parse_package_json, parse_requirements
from services.metadata import enrich_dependency
from services.scoring import calculate_score, classify_risk, recommend_action
from services.unused import get_unused_dependencies

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Dependency Graveyard API running"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()
    filename = file.filename

    if filename.endswith("package.json"):
        deps = parse_package_json(content)
    elif filename.endswith("requirements.txt"):
        deps = parse_requirements(content)
    else:
        return {"error": "Unsupported file type"}
    enriched = [enrich_dependency(dep) for dep in deps]
    # 🧹 unused deps
    unused = get_unused_dependencies()

    final_output = []

    for dep in enriched:
        score = calculate_score(dep)
        risk = classify_risk(score)
        action = recommend_action(dep, score)

        dep_name = dep["name"]

        final_output.append({
            **dep,
            "score": score,
            "risk": risk,
            "action": "REMOVE" if dep_name in unused else action
        })
    return {"dependencies": final_output,
            "unused_dependencies": unused }

def get_unused_dependencies():
    return ["moment", "lodash"]