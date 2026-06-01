print("======================================")
print("     AI RECOMMENDATION SYSTEM")
print("======================================")

recommendation_data = {
    "Python Programming": ["python", "coding", "technology"],
    "Machine Learning": ["ai", "python", "technology"],
    "Artificial Intelligence": ["ai", "machine learning", "technology"],
    "Cloud Computing": ["cloud", "aws", "technology"],
    "DevOps": ["automation", "cloud", "technology"],
    "Cyber Security": ["security", "hacking", "technology"],
    "Data Science": ["data", "analytics", "python"],
    "Web Development": ["html", "css", "javascript", "coding"],
    "Android Development": ["mobile", "java", "coding"]
}

user_input = input("\nEnter your interests (comma separated): ")

user_interests = user_input.lower().split(",")

cleaned_interests = []

for interest in user_interests:
    cleaned_interests.append(interest.strip())

recommendations = []

for course, tags in recommendation_data.items():

    similarity_score = 0

    for interest in cleaned_interests:

        if interest in tags:
            similarity_score += 1

    if similarity_score > 0:
        recommendations.append((course, similarity_score))

recommendations.sort(key=lambda x: x[1], reverse=True)

print("\n======================================")
print("       RECOMMENDED COURSES")
print("======================================")

if len(recommendations) > 0:

    for course, score in recommendations:
        print(f"{course}  --->  Match Score: {score}")

else:
    print("No matching recommendations found.")

print("\n======================================")
print(" Thank You For Using The System ")
print("======================================")