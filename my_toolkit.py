# my_toolkit.py
test_scores = [85, 92, 78, 95, 88, 70, 93]
def calculate_average(scores):
    if not scores:
        return 0
    return sum(scores) / len(scores)
print(f"Average: {calculate_average(test_scores):.2f}")

# finding the max and min score
def find_max_min(scores):
    if not scores:
        return None, None
    return max(scores), min(scores)
print(f"max/min: {find_max_min(test_scores)}")

# count_occurrences(items, target)
def count_occurrences(items, target):
    count = 0
    for item in items:
        if item == target:
            count += 1
    return count
print(f"count of 85: {count_occurrences(test_scores, 85)}")

# is_palindrome(text)
def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]
print(f"'racecar' palindrome: {is_palindrome('racecar')}")
print(f"'hello' palindrome: {is_palindrome('hello')}")

# create_report(title, scores)
def create_report(title, scores):
    average = calculate_average(scores)
    max_score, min_score = find_max_min(scores)
    return f"{title}\nAverage: {average:.2f}\nMax: {max_score}\nMin: {min_score}"
print(create_report("class scores", test_scores))




    