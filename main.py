with open("records.txt", "r", encoding="utf-8") as file:
    content = file.read()

print("=== SPORTS MATCH APPEARANCES ===")
print(content.rstrip())

with open("records.txt", "r", encoding="utf-8") as file:
    number = 1
    for line in file:
        clean_line = line.strip()
        if clean_line != "":
            print(f"{number}. {clean_line}")
            number = number + 1

with open("records.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

records = []
for line in lines:
    clean_line = line.strip()
    if clean_line == "":
        continue

    parts = clean_line.split(";")
    record = {
        "name": parts[0].strip(),
        "category": parts[1].strip(),
        "status": parts[2].strip(),
        "value": float(parts[3].strip()),
        "code": parts[4].strip()
    }
    records.append(record)

print(records)

search_term = input("Enter athlete name or category to search: ").strip().lower()

if search_term == "":
    print("Search term cannot be empty.")
else:
    found = False
    with open("records.txt", "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if clean_line != "" and search_term in clean_line.lower():
                print(clean_line)
                found = True

    if not found:
        print("No matching records")

record_count = len(records)

all_points = []
for record in records:
    all_points.append(record["value"])

total_points = sum(all_points)
min_points = min(all_points)
max_points = max(all_points)

with open("summary.txt", "w", encoding="utf-8") as file:
    file.write("Sports Match Appearances Summary\n")
    file.write("Number of records: " + str(record_count) + "\n")
    file.write("Total points scored: " + str(total_points) + " points\n")
    file.write("Smallest score: " + str(min_points) + " points\n")
    file.write("Largest score: " + str(max_points) + " points\n")

print("Summary saved to summary.txt")

name = input("Enter athlete name: ").strip()
category = input("Enter match category (league/friendly): ").strip()
status = input("Enter status (won/lost): ").strip()
value = input("Enter points scored: ").strip()
code = input("Enter match code (e.g., LGE-110): ").strip()

new_line = f"{name}; {category}; {status}; {value}; {code}"

# Check if the file already ends with a newline so the new record starts on its own line
with open("records.txt", "r", encoding="utf-8") as file:
    existing_text = file.read()

with open("records.txt", "a", encoding="utf-8") as file:
    if existing_text != "" and not existing_text.endswith("\n"):
        file.write("\n")
    file.write(new_line + "\n")

print("\nUpdated records.txt:")
with open("records.txt", "r", encoding="utf-8") as file:
    print(file.read().rstrip())

cancelled = False

while True:
    user_input = input("Enter points scored (or 'q' to cancel): ").strip()

    if user_input.lower() == "q":
        cancelled = True
        break

    try:
        value = float(user_input)
    except ValueError:
        print("Invalid input. Please enter a number like 0 or 5.")
        continue

    if value < 0:
        print("Points cannot be negative. Please enter 0 or a positive number.")
    else:
        break

if cancelled:
    print("Cancelled. No record was added.")
else:
    name = input("Enter athlete name: ").strip()
    category = input("Enter match category (league/friendly): ").strip()
    status = input("Enter status (won/lost): ").strip()
    code = input("Enter match code (e.g., LGE-111): ").strip()

    new_line = f"{name}; {category}; {status}; {value}; {code}"

    with open("records.txt", "r", encoding="utf-8") as file:
        existing_text = file.read()

    with open("records.txt", "a", encoding="utf-8") as file:
        if existing_text != "" and not existing_text.endswith("\n"):
            file.write("\n")
        file.write(new_line + "\n")

    print("New match record saved.")


def calculate_average(total, count):
    try:
        average = total / count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return average


print("Positive count test:", calculate_average(47, 9))
print("Zero count test:", calculate_average(0, 0))


def show_file_summary(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("Missing file:", filename)
        print()
    else:
        nonempty_lines = 0
        word_count = 0

        for line in lines:
            clean_line = line.strip()
            if clean_line != "":
                nonempty_lines = nonempty_lines + 1
                words = clean_line.split()
                word_count = word_count + len(words)

        print("File:", filename)
        print("Nonempty lines:", nonempty_lines)
        print("Approximate word count:", word_count)
        print()


show_file_summary("records.txt")
show_file_summary("missing_file.txt")
show_file_summary("season_notes.txt")

import json

# Save records to a JSON file
with open("records.json", "w", encoding="utf-8") as file:
    json.dump(records, file, indent=4)

# Read records back from the JSON file
with open("records.json", "r", encoding="utf-8") as file:
    restored_records = json.load(file)

print("Restored records:")
for record in restored_records:
    print(record)

total_points = 0
for record in restored_records:
    total_points = total_points + record["value"]

print("Number of restored records:", len(restored_records))
print("Total points scored:", total_points, "points")

import json

filename = "username.json"

try:
    with open(filename, "r", encoding="utf-8") as file:
        username = json.load(file)
except FileNotFoundError:
    while True:
        username = input("First run! Please enter your name: ").strip()
        if username != "":
            break
        print("Name cannot be empty. Please try again.")

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(username, file)
    print(f"Hello, {username}! I saved your name for next time.")
else:
    print(f"Welcome back, {username}! Ready to check your sports matches?")

import json

DATA_FILE = "records.json"


def load_records(filename):
    """Load match records from a JSON file. Return an empty list if missing."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []
    else:
        return data


def save_records(filename, records_list):
    """Save match records to a JSON file."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(records_list, file, indent=4)


def collect_new_record():
    """Ask the user for a new match record with numeric validation. Return None if cancelled."""
    while True:
        user_input = input("Enter points scored (or 'q' to cancel): ").strip()

        if user_input.lower() == "q":
            return None

        try:
            points = float(user_input)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if points < 0:
            print("Points cannot be negative. Please enter 0 or a positive number.")
        else:
            break

    name = input("Enter athlete name: ").strip()
    category = input("Enter match category (league/friendly): ").strip()
    status = input("Enter status (won/lost): ").strip()
    code = input("Enter match code (e.g., LGE-112): ").strip()

    new_record = {
        "name": name,
        "category": category,
        "status": status,
        "value": points,
        "code": code
    }
    return new_record


def calculate_summary(records_list):
    """Calculate total count, total points, average, min, and max for a list of records."""
    if len(records_list) == 0:
        return None

    all_points = []
    for record in records_list:
        all_points.append(record["value"])

    total_count = len(records_list)
    total_points = sum(all_points)
    average_points = total_points / total_count
    min_points = min(all_points)
    max_points = max(all_points)

    summary = {
        "count": total_count,
        "total": total_points,
        "average": average_points,
        "min": min_points,
        "max": max_points
    }
    return summary


def display_summary(summary):
    """Display a readable sports match summary or a message when there is no data."""
    if summary is None:
        print("No records available")
        return

    print("\n=== SPORTS MATCH SUMMARY ===")
    print("Total matches:", summary["count"])
    print("Total points scored:", summary["total"], "points")
    print(f"Average points scored: {summary['average']:.2f} points")
    print("Minimum points scored:", summary["min"], "points")
    print("Maximum points scored:", summary["max"], "points")


def main():
    """Run the main sports match tracker program."""
    records_list = load_records(DATA_FILE)
    print("Loaded records:", len(records_list))

    new_record = collect_new_record()
    if new_record is not None:
        records_list.append(new_record)
        save_records(DATA_FILE, records_list)
        print("New record saved.")
    else:
        print("Cancelled adding a new record.")

    summary = calculate_summary(records_list)
    display_summary(summary)


main()
