from datetime import datetime

def calculate_score(dep):
    score = 100

    # 🔴 CVE penalty
    if dep.get("cve_count", 0) > 0:
        score -= 40

    # 🟡 outdated version
    if dep.get("version") != dep.get("latest_version"):
        score -= 15

    # 🟡 low maintainers
    if dep.get("maintainers", 0) <= 1:
        score -= 10

    # 🔴 old package (based on last update)
    try:
        last_updated = dep.get("last_updated")
        if last_updated and last_updated != "unknown":
            last_date = datetime.fromisoformat(last_updated.replace("Z", ""))
            years_old = (datetime.now() - last_date).days / 365

            if years_old > 2:
                score -= 20
    except:
        pass

    return max(score, 0)

def classify_risk(score):
    if score >= 70:
        return "LOW"
    elif score >= 40:
        return "MEDIUM"
    else:
        return "HIGH"

def recommend_action(dep, score):
    if dep.get("cve_count", 0) > 0:
        return "REPLACE"

    if score < 40:
        return "REMOVE"

    if dep.get("version") != dep.get("latest_version"):
        return "UPGRADE"

    return "KEEP"