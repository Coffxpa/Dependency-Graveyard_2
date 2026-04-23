import subprocess
import json

def get_unused_dependencies(project_path="."):
    try:
        result = subprocess.run(
            ["depcheck", "--json"],
            cwd=project_path,
            capture_output=True,
            text=True
        )

        data = json.loads(result.stdout)
        return data.get("dependencies", [])
    
    except:
        return []