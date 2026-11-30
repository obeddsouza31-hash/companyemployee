OVERTIME_MULTIPLIER = 1.5

def calculate_overtime_pay(hourly_wage, overtime_hours):
    overtime_rate = hourly_wage * OVERTIME_MULTIPLIER
    return overtime_rate * overtime_hours

def main():
    employee_name = input("Enter employee name: ").strip()
    hourly_wage = float(input("Enter regular hourly wage: "))
    overtime_hours = float(input("Enter overtime hours worked: "))

    if hourly_wage < 0 or overtime_hours < 0:
        print("Hourly wage and overtime hours cannot be negative.")
        return

    overtime_pay = calculate_overtime_pay(hourly_wage, overtime_hours)

    print("\n--- Overtime Summary ---")
    print(f"Employee Name: {employee_name}")
    print(f"Overtime Rate (1.5x): {hourly_wage * OVERTIME_MULTIPLIER:.2f}")
    print(f"Overtime Hours: {overtime_hours:.2f}")
    print(f"Total Overtime Payment: {overtime_pay:.2f}")

if __name__ == "__main__":
    main()
