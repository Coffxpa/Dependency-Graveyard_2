import json

def parse_package_json(content: bytes):
    data = json.loads(content)

    dependencies = []

    for name, version in data.get("dependencies", {}).items():
        dependencies.append({
            "name": name,
            "version": version,
            "type": "direct"
        })

    for name, version in data.get("devDependencies", {}).items():
        dependencies.append({
            "name": name,
            "version": version,
            "type": "dev"
        })

    return dependencies


def parse_requirements(content: bytes):
    lines = content.decode().splitlines()

    dependencies = []

    for line in lines:
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        if "==" in line:
            name, version = line.split("==")
        else:
            name, version = line, "latest"

        dependencies.append({
            "name": name,
            "version": version,
            "type": "direct"
        })

    return dependencies