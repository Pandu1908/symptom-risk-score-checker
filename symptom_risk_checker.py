symptoms = {
    "fever": 2,
    "cough": 1,
    "headache": 1,
    "breathing_problem": 3,
    "chest_pain": 4
}

score = 0

print("Enter your symptoms:")
print("Available:", ", ".join(symptoms.keys()))

user_input = input("Symptoms (comma separated): ").lower()

for symptom in user_input.split(","):
    symptom = symptom.strip()

    if symptom in symptoms:
        score += symptoms[symptom]

print("\nRisk Score:", score)

if score >= 4:
    print("⚠️ Consider contacting a healthcare professional.")
else:
    print("No high-risk pattern detected by this simple checker.")

print("\nNote: This is only a programming demonstration, not a medical diagnosis.")
