```python
"""
Online Quiz Management System - Main Application
Developed in Python for Project Management with Git (25CSE362)
"""

from questions import QUIZ_QUESTIONS
from evaluator import calculate_score, determine_grade


def display_header():
    print("=" * 60)
    print("          ONLINE QUIZ MANAGEMENT SYSTEM")
    print("    New Horizon College of Engineering (CSE)")
    print("=" * 60)
    print("Instructions: Choose A, B, C, or D for each question.")
    print("              Each correct answer carries 1 mark.")
    print("-" * 60)


def get_student_details():
    while True:
        name = input("Enter Student Name : ").strip()
        usn = input("Enter Student USN  : ").strip().upper()
        if name and usn:
            return name, usn
        print("Error: Student Name and USN cannot be empty. Please try again.")


def conduct_quiz(questions):
    responses = []
    for q in questions:
        print(f"\nQ{q['id']}. {q['question']}")
        for key, text in q["options"].items():
            print(f"   {key}) {text}")
        while True:
            ans = input("Your Answer (A/B/C/D): ").strip().upper()
            if ans in ("A", "B", "C", "D"):
                responses.append((q, ans))
                break
            print("Invalid choice! Please enter A, B, C, or D.")
    return responses


def display_result(name, usn, correct, total, percentage, grade, status, detailed):
    print("\n" + "=" * 60)
    print("                  FINAL QUIZ RESULT")
    print("=" * 60)
    print(f"Student Name : {name}")
    print(f"Student USN  : {usn}")
    print(f"Total Score  : {correct} / {total}")
    print(f"Percentage   : {percentage:.2f}%")
    print(f"Grade        : {grade}")
    print(f"Result Status: {status}")
    print("-" * 60)
    print("Answer Review:")
    for item in detailed:
        mark = "CORRECT" if item["is_correct"] else f"WRONG (Ans: {item['correct_answer']})"
        print(f"  Q{item['id']}: Your Answer = {item['selected']}  -->  {mark}")
    print("=" * 60)
    if status == "PASS":
        print(f"Congratulations {name}! You have successfully cleared the quiz.")
    else:
        print(f"Keep practicing, {name}! Review the answers above and retry.")
    print("=" * 60)


def main():
    display_header()
    name, usn = get_student_details()
    print(f"\nWelcome {name} ({usn})! Starting the quiz ({len(QUIZ_QUESTIONS)} Questions)...")
    responses = conduct_quiz(QUIZ_QUESTIONS)
    correct, total, percentage, detailed = calculate_score(responses)
    grade, status = determine_grade(percentage)
    display_result(name, usn, correct, total, percentage, grade, status, detailed)


if __name__ == "__main__":
    main()
```
