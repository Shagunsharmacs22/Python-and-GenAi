feedback_scores = [4.5, 3.8, 4.2, 4.0, 4.4]
total_score = 0

for score in feedback_scores:
    total_score += score

average_score = total_score / len(feedback_scores)

print(f"Average score: {average_score:.2f}")

if average_score >= 4.0:
    print("High Satisfaction")
else:
    print("Needs Improvement")
