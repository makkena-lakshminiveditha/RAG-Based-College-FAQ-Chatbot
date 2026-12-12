
from app import generate_answer

# Test questions and expected answers
test_cases = [
    {
        "question": "Which courses are available?",
        "expected": "B.Tech"
    },
    {
        "question": "What is the admission process?",
        "expected": "admission portal"
    },
    {
        "question": "Where is the college located?",
        "expected": "Hyderabad"
    },
    {
        "question": "What documents are required for admission?",
        "expected": "academic certificates"
    },
    {
        "question": "Are hostel facilities available?",
        "expected": "hostel facilities"
    },
    {
        "question": "Is transportation available?",
        "expected": "transportation"
    },
    {
        "question": "What is the library facility?",
        "expected": "academic books"
    },
    {
        "question": "Are placement opportunities available?",
        "expected": "placement assistance"
    },
    {
        "question": "What is the annual fee?",
        "expected": "I could not find this information in the provided dataset."
    },
    {
        "question": "Who is the Prime Minister of India?",
        "expected": "I could not find this information in the provided dataset."
    }
]

passed = 0

for number, test in enumerate(test_cases, start=1):

    answer, sources = generate_answer(test["question"])

    if test["expected"].lower() in answer.lower():
        status = "PASS"
        passed += 1
    else:
        status = "FAIL"

    print(f"\nTest {number}: {status}")
    print("Question:", test["question"])
    print("Expected:", test["expected"])
    print("Actual:", answer)

print("\n========== TEST SUMMARY ==========")
print("Total tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", len(test_cases) - passed)
print("Accuracy:", round(passed / len(test_cases) * 100, 2), "%")
