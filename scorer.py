import json

with open("candidate.json", "r") as file:
    candidate = json.load(file)

print(candidate)

def learning_score(candidate):

    skills = len(candidate["skills"])
    certs = len(candidate["certifications"])
    projects = len(candidate["projects"])

    score = (
        skills * 5 +
        certs * 10 +
        projects * 5
    )

    return min(score,100)

def growth_score(candidate):

    total_growth = (
        len(candidate["skills"])
        +
        len(candidate["certifications"])
        +
        len(candidate["projects"])
    )

    years = candidate["experience_years"]

    score = (total_growth / years) * 10

    return min(score,100)

def career_score(candidate):

    levels = len(candidate["career_progression"])

    score = levels * 25

    return min(score,100)

def project_score(candidate):

    total = 0

    for project in candidate["projects"]:

        score = 0

        if project["github"]:
            score += 40

        if project["readme"]:
            score += 30

        if project["deployment"]:
            score += 30

        total += score

    return total / len(candidate["projects"])

def evidence_score(candidate):

    cert_score = len(
        candidate["certifications"]
    ) * 20

    github_projects = sum(
        project["github"]
        for project in candidate["projects"]
    )

    github_score = github_projects * 15

    score = cert_score + github_score

    return min(score,100)

def verification_score(
        learning,
        growth,
        career,
        project,
        evidence):

    score = (
        0.2*learning +
        0.2*growth +
        0.2*career +
        0.2*project +
        0.2*evidence
    )

    return round(score,2)

learning = learning_score(candidate)

growth = growth_score(candidate)

career = career_score(candidate)

project = project_score(candidate)

evidence = evidence_score(candidate)

verification = verification_score(
    learning,
    growth,
    career,
    project,
    evidence
)

print("Learning Score:", learning)
print("Growth Score:", growth)
print("Career Score:", career)
print("Project Score:", project)
print("Evidence Score:", evidence)
print("Verification Score:", verification)