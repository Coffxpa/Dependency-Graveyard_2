import requests

def get_npm_metadata(package_name):
    url = f"https://registry.npmjs.org/{package_name}"
    
    try:
        res = requests.get(url)
        if res.status_code != 200:
            return None
        
        data = res.json()

        latest_version = data["dist-tags"]["latest"]
        latest_data = data["versions"][latest_version]

        return {
            "latest_version": latest_version,
            "last_updated": data.get("time", {}).get(latest_version, "unknown"),
            "maintainers": len(data.get("maintainers", []))
        }

    except Exception as e:
        return {"error": str(e)}
    
def get_vulnerabilities(package_name, ecosystem="npm"):
    url = "https://api.osv.dev/v1/query"

    payload = {
        "package": {
            "name": package_name,
            "ecosystem": ecosystem
        }
    }

    try:
        res = requests.post(url, json=payload)
        if res.status_code != 200:
            return {"cve_count": 0}

        data = res.json()
        vulns = data.get("vulns", [])

        return {
            "cve_count": len(vulns),
            "vulnerabilities": [
                {
                    "id": v.get("id"),
                    "summary": v.get("summary")
                }
                for v in vulns[:3]  # limit output
            ]
        }

    except:
        return {"cve_count": 0}
    
def enrich_dependency(dep):
    name = dep["name"]

    meta = get_npm_metadata(name)
    vuln = get_vulnerabilities(name)

    return {
        **dep,
        **(meta or {}),
        **vuln
    }