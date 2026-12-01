
import json
import csv
import requests
from datetime import datetime

# Configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2"

INPUT_FILE = "golden_set.json"
OUTPUT_FILE = "baseline_results.csv"

RELEASE = "v0.1"


# Load golden question set
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    questions = json.load(file)

print("=" * 40)
print("GOLDEN QUESTION SET")
print("=" * 40)
print("Total Questions:", len(questions))
print("Model:", MODEL_NAME)

print("\n" + "=" * 40)
print("BASELINE RUN STARTED")
print("=" * 40)


# Get answer from Ollama
def get_llm_answer(question):

    payload = {
        "model": MODEL_NAME,
        "prompt": question,
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    return response.json()["response"]


# Calculate keyword score
def calculate_score(answer, keywords):

    answer_lower = answer.lower()

    matched = []
    missing = []

    for keyword in keywords:

        if keyword.lower() in answer_lower:
            matched.append(keyword)
        else:
            missing.append(keyword)

    if len(keywords) > 0:
        score = (len(matched) / len(keywords)) * 100
    else:
        score = 0

    return score, matched, missing


# Store results
results = []

pass_count = 0
review_count = 0
error_count = 0

total_score = 0
successful_count = 0


# Process all questions
for index, item in enumerate(questions, start=1):

    qid = item["id"]
    question = item["question"]
    expected_answer = item["expected_answer"]
    keywords = item["keywords"]
    source = item.get("source", "")

    try:

        # Get LLM answer
        llm_answer = get_llm_answer(question)

        # Calculate score
        score, matched, missing = calculate_score(
            llm_answer,
            keywords
        )

        # Determine status
        if score >= 60:
            status = "PASS"
            pass_count += 1
        else:
            status = "REVIEW"
            review_count += 1

        total_score += score
        successful_count += 1

    except Exception as e:

        llm_answer = "ERROR: " + str(e)
        matched = []
        missing = keywords
        score = 0
        status = "ERROR"

        error_count += 1

    # Short terminal output
    print(
        f"{qid} | Score: {score:.2f}% | Status: {status}"
    )

    # Save complete result
    results.append({
        "Question_ID": qid,
        "Question": question,
        "Expected_Answer": expected_answer,
        "LLM_Answer": llm_answer,
        "Matched_Keywords": ", ".join(matched),
        "Missing_Keywords": ", ".join(missing),
        "Score": round(score, 2),
        "Status": status,
        "Source": source,
        "Model": MODEL_NAME,
        "Release": RELEASE
    })


# Save results to CSV
fieldnames = [
    "Question_ID",
    "Question",
    "Expected_Answer",
    "LLM_Answer",
    "Matched_Keywords",
    "Missing_Keywords",
    "Score",
    "Status",
    "Source",
    "Model",
    "Release"
]

with open(
    OUTPUT_FILE,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(results)


# Calculate average score
if successful_count > 0:
    average_score = total_score / successful_count
else:
    average_score = 0


# Final summary
print("\n" + "=" * 40)
print("BASELINE RUN COMPLETED")
print("=" * 40)

print("Total Questions:", len(questions))
print("PASS:", pass_count)
print("REVIEW:", review_count)
print("ERROR:", error_count)

print("Average Keyword Coverage:", round(average_score, 2), "%")

print("Model:", MODEL_NAME)
print("Release:", RELEASE)

print("\nResults saved to:", OUTPUT_FILE)
print("Completed at:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

print("=" * 40)
