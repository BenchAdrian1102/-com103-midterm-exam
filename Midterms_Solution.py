# Student Name: Banting, Bench Adrian M.
# Section: BSIT 1A - Software Engineering

def main():
    # 1. Ask for name and budget
    student_name = input("Student name: ")
    weekly_budget = float(input("Weekly budget: "))
    
    # Hardcoded categories
    categories = ["Food & Drinks", "Transportation", "Mobile / Internet", "School Supplies", "Entertainment"]
    
    # 2. Display categories using a loop
    print("\nWEEKLY EXPENSE -- CATEGORIES")
    print("-" * 30)
    for i, cat in enumerate(categories, 1):
        print(f"{i}. {cat}")
    print("-" * 30)

if __name__ == "__main__":
    main()