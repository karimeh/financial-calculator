import math

def calculate_finance():
    print("=== Financial Target & Sales Calculator ===")
    print("-------------------------------------------")
    
    try:
        # 1. Inputs from the user
        target_amount = float(input("Enter total target amount ($): "))
        daily_income = float(input("Enter daily income/saving amount ($): "))
        exchange_rate = float(input("Enter exchange rate for the second currency (1$ = ?): "))
        compound_rate = float(input("Enter compound periodic growth rate (%): "))
        
        # Validating basic inputs to avoid division by zero or infinite loops
        if target_amount <= 0 or daily_income <= 0 or exchange_rate <= 0:
            print("\n[Error] Target, daily amount, and exchange rate must be greater than zero.")
            return

        print("\n================ RESULTS ================")

        # 2. Conversion to the second currency
        converted_currency = target_amount * exchange_rate
        print(f"1. Value in Second Currency: {converted_currency:,.2f}")
        print("-------------------------------------------")

        # 3. Linear Time Calculation (Years, Months, Weeks, Days)
        total_days = int(target_amount / daily_income)
        
        years = total_days // 365
        remaining_days = total_days % 365
        
        months = remaining_days // 30
        remaining_days = remaining_days % 30
        
        weeks = remaining_days // 7
        days = remaining_days % 7
        
        print(f"2. Time Required (Linear): {total_days:,} total days")
        print(f"   Equivalent to: {years} year(s), {months} month(s), {weeks} week(s), and {days} day(s)")
        print("-------------------------------------------")

        # 4. Product Sales Volumetrics (Based on specific profit margins)
        profit_margins = [5, 10, 25, 50, 75, 100, 150, 200, 500]
        print("3. Sales/Services Required to Hit Target:")
        for profit in profit_margins:
            sales_needed = math.ceil(target_amount / profit)
            print(f"   - Product with ${profit:3} profit: Requires {sales_needed:,} sales")
        print("-------------------------------------------")

        # 5. Compound Interest Timeline Calculation
        # Formula: Target = Initial * (1 + r)^t  ->  t = log(Target/Initial) / log(1 + r)
        print("4. Compound Effect Timeline:")
        if compound_rate > 0:
            if target_amount > daily_income:
                r = compound_rate / 100.0
                periods = math.log(target_amount / daily_income) / math.log(1 + r)
                print(f"   Starting with a ${daily_income:,} base at a {compound_rate}% growth rate,")
                print(f"   it will take approximately {math.ceil(periods):,} periods to reach ${target_amount:,}.")
            else:
                print("   Your initial base amount already meets or exceeds the target.")
        else:
            print("   Compound rate must be greater than 0% to calculate compound timeline.")
            
        print("=========================================")

    except ValueError:
        print("\n[Error] Invalid input. Please enter numbers only.")

if __name__ == "__main__":
    calculate_finance()