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

    # 3. Accept 4 expense entries
    logged_expenses = []
    total_spent = 0.0
    threshold = weekly_budget * 0.25 

    for i in range(1, 5):
        print(f"\n--- EXPENSE {i} ---")
        choice = int(input("Category (0 to skip): "))
        
        if choice == 0:
            continue
            
        if 1 <= choice <= 5:
            description = input("Description: ")
            amount = float(input("Amount: "))
            
            # 5. High Expense Alert tag
            tag = "! High Expense Alert!" if amount > threshold else ""
            
            logged_expenses.append({
                "category": categories[choice-1],
                "desc": description,
                "amt": amount,
                "tag": tag
            })
            total_spent += amount

if __name__ == "__main__":
    main()