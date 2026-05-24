from pathlib import Path
print(__name__)

def total_salary(path):
    total = 0
    count = 0
    try:
        with open(path, "r") as fh:
            for line in fh:
                _, salary = line.split(",")
                total += int(salary)
                count += 1
        average = total / count
        return total, average
    except (FileNotFoundError, ValueError) as error:
        print(error)
    return 0, 0

if __name__ == "__main__":
    total, average = total_salary("Salary_file.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
