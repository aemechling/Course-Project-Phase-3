#Ashley Mechling
#CIS261 
#Course Project Phase 3
#08/10/2025

from decimal import Decimal, ROUND_HALF_UP
from datetime import datetime, timedelta

FILENAME = "employees.txt"

#Get and validated numeric input from user
def get_input(prompt, min_val=0, max_val=float('inf')):
    while True:
        try:
            value = Decimal(input(prompt))
            if min_val <= value <= max_val:
                return value
            else: 
                print(f"Value must be between {min_val} and {max_val}.")
        except:
            print("Invalid input, please enter a number.")

def get_employee_name():
   return input("Enter employee name or type 'end' to terminate: ")
    
def get_from_date():
    while True:
        try:
            date_from_str = input("Enter your start date (mm/dd/yyyy): ")
            date_from = datetime.strptime(date_from_str, "%m/%d/%Y")
            return date_from
        except ValueError:
            print("Invalid date format. Please try again (mm/dd/yyyy).")

def get_to_date():
    while True:
        try:
            date_to_str = input("Enter your end date (mm/dd/yyyy): ")
            date_to = datetime.strptime(date_to_str, "%m/%d/%Y")
            return date_to
        except ValueError:
            print("Invalid date format. Please try again (mm/dd/yyyy).")

def get_hours_worked():
    return get_input("Enter hours worked:  ", min_val=0)
def get_hourly_rate():
    return get_input("Please enter your hourly rate: ", min_val=0)
def get_inc_tax_rate():
    return get_input("Enter your income tax rate (%): ", min_val=0, max_val=100)
def calculate_gross_pay(hours, rate):
    return hours * rate
def calculate_tax_amount(gross_pay_amount, tax_rate_percentage):
    return gross_pay_amount *(tax_rate_percentage / Decimal("100"))
def calculate_net_pay(gross_pay_amount, tax_amount):
    return gross_pay_amount - tax_amount
    

#Print Employee Info
def display_employee(name, start_date, end_date, hours, rate, tax_percentage, gross, tax_amt, net):
    print("\nEmployee time and pay info:")
    print(f"Employee Name: {name}")
    print(f"Start Date: {start_date.strftime('%m/%d/%Y')} End Date: {end_date.strftime('%m/%d/%Y')}")
    print(f"Hours worked: {hours}")
    print(f"Hourly Rate: ${rate.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}") 
    print(f"Gross Pay: ${gross.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")
    print(f"Income Tax Rate: {tax_percentage.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}%")
    print(f"Tax Amount: ${tax_amt.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")
    print(f"Net Pay: ${net.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")

def display_employee_totals(name, start_date, end_date, hours, rate, tax_percentage, gross, tax_amt, net):
    print(f"{start_date.strftime('%m/%d/%Y')}  {end_date.strftime('%m/%d/%Y')}  "
    f"{name}  " 
    f"{hours}  "
    f"${rate.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}  " 
    f"${gross.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}  "
    f"{tax_percentage.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}%  "
    f"${tax_amt.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}  "
    f"${net.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")

def display_totals(totals_dict):
    if totals_dict["employees"] >0:
        print("\n --- Payroll Totals ---")
        print(f"Total Employees: {totals_dict['employees']}")
        print(f"Totals Hours: {totals_dict['hours'].quantize(Decimal('0.00'))}")
        print(f"Total Gross Pay: ${totals_dict['gross'].quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")
        print(f"Total Income Tax: ${totals_dict['tax'].quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")
        print(f"Total Net Pay: ${totals_dict['net'].quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")
    else:
        print("No records matched your criteria.")

#New function update write employee data to file in pipe-delimited
def write_employee_to_file(from_date, to_date, name, hours, rate, tax_rate):
    with open(FILENAME, "a") as f:
        line = (
            f"{from_date.strftime( '%m/%d/%Y')}|"
            f"{to_date.strftime( '%m/%d/%Y')}|"
            f"{name}|"
            f"{hours}|"
            f"{rate}|"
            f"{tax_rate}\n"
        )
        f.write(line)
        
#read and generate payroll, replaces process employees
def generate_payroll_report():
    totals = {
        "employees": 0,
        "hours": Decimal("0.00"),
        "gross": Decimal("0.00"),
        "tax": Decimal("0.00"),
        "net": Decimal("0.00"),
    }

#Get Report Filter
    while True:
        report_date_input = input("\nEnter FROM date for report (mm/dd/yyyy) or 'All': ").strip()
        if report_date_input.lower() == "all":
            report_date = "all"
            break
        try:
            datetime.strptime(report_date_input, "%m/%d/%Y")
            report_date = report_date_input
            break
        except ValueError:
            print("Invalid date format. Please try again.")
    try:
        with open(FILENAME, "r") as f:
            for line in f:
                try:
                    from_date, to_date, name, hours, rate, tax_rate = line.strip().split("|")
                    if report_date != "all" and from_date != report_date:
                        continue
                   
                    from_date = datetime.strptime(from_date, "%m/%d/%Y")
                    to_date = datetime.strptime(to_date, "%m/%d/%Y")
                    hours = Decimal(hours)
                    rate = Decimal(rate)
                    tax_rate = Decimal(tax_rate)

                    gross = calculate_gross_pay(hours, rate)
                    tax_amt = calculate_tax_amount(gross, tax_rate)
                    net = calculate_net_pay(gross, tax_amt)

                    display_employee_totals(name, from_date, to_date, hours, rate, tax_rate, gross, tax_amt, net)
 
                    #update totals
                    totals["employees"] += 1
                    totals["hours"] += hours
                    totals["gross"] += gross
                    totals["tax"] += tax_amt
                    totals["net"] += net
                except ValueError as e:
                    print(f"Skipping mailformed record: {line.strip()}. Error: {e}")

        display_totals(totals)
    except FileNotFoundError:
        print("No employee records found. Run the data entry first. ")

 #Start the loop
def main():
    print("Welcome to the payroll system.")   
    
    while True:
        name = get_employee_name()
        if name.lower() == "end":
            break
        start_date = get_from_date()
        end_date = get_to_date()
        hours = get_hours_worked()
        rate = get_hourly_rate()
        tax_percentage = get_inc_tax_rate()

        gross= calculate_gross_pay(hours, rate)
        tax_amt = calculate_tax_amount(gross, tax_percentage)
        net = calculate_net_pay(gross, tax_amt)

        display_employee(name, start_date, end_date, hours, rate, tax_percentage, gross, tax_amt, net)

        write_employee_to_file(start_date, end_date, name, hours, rate, tax_percentage)

    generate_payroll_report()
            
         
if __name__ == "__main__":
    main()






