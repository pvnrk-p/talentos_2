import json

# Read candidate data
with open("candidate.json", "r") as file:
    candidate = json.load(file)

print("Candidate Loaded:", candidate["name"])


# -----------------------------
# Learning Score
# -----------------------------
def learning_score(candidate):

    skills = len(candidate["skills"])
    certs = len(candidate["certifications"])
    projects = len(candidate["projects"])

    score = (
        skills * 5 +
        certs * 10 +
        projects * 5
    )

    return min(score, 100)


# -----------------------------
# Growth Score
# -----------------------------
def growth_score(candidate):

    total_growth = (
        len(candidate["skills"])
        + len(candidate["certifications"])
        + len(candidate["projects"])
    )

    years = candidate["experience_years"]

    score = (total_growth / years) * 10

    return min(score, 100)


# -----------------------------
# Career Score
# -----------------------------
def career_score(candidate):

    levels = len(candidate["career_progression"])

    score = levels * 25

    return min(score, 100)


# -----------------------------
# Project Score
# -----------------------------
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


# -----------------------------
# Evidence Score
# -----------------------------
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

    return min(score, 100)


# -----------------------------
# Final Verification Score
# -----------------------------
def verification_score(
        learning,
        growth,
        career,
        project,
        evidence):

    score = (
        0.2 * learning +
        0.2 * growth +
        0.2 * career +
        0.2 * project +
        0.2 * evidence
    )

    return round(score, 2)


# -----------------------------
# Generate Scores
# -----------------------------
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


# -----------------------------
# Explainability
# -----------------------------
strengths = []

if project >= 70:
    strengths.append("Strong Projects")

if evidence >= 50:
    strengths.append("Verified Credentials")

if growth >= 40:
    strengths.append("Good Learning Growth")

if career >= 50:
    strengths.append("Career Progression")


# -----------------------------
# Display Results
# -----------------------------
print("\n===== Candidate Analysis =====")

print("Learning Score:", learning)
print("Growth Score:", growth)
print("Career Score:", career)
print("Project Score:", project)
print("Evidence Score:", evidence)
print("Verification Score:", verification)

print("\nStrengths:")
for strength in strengths:
    print("-", strength)


# -----------------------------
# Save Output JSON
# -----------------------------
result = {
    "candidate": candidate["name"],
    "learning_score": learning,
    "growth_score": growth,
    "career_score": career,
    "project_score": project,
    "evidence_score": evidence,
    "verification_score": verification,
    "strengths": strengths
}

with open("output.json", "w") as file:
    json.dump(result, file, indent=4)

print("\nResults saved to output.json")