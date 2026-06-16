"""
Supervisor Administrative Assistant - Absence Tracking & Compliance System
Designed for Pythonista (iOS)
Zero Dependencies | Offline Execution | JSON Persistence
"""

import os
import sys
import json
from datetime import datetime, timedelta

# =============================================================================
# SYSTEM CONFIGURATION & COMPLIANCE THRESHOLDS
# =============================================================================
# Managers can adjust these variables to match changing company policies.

DATA_STORE_PATH = "employee_absence_ledger.json"
ROLLING_WINDOW_DAYS = 90  # Only evaluate absences within this trailing window

# Absence count thresholds triggering compliance actions
TIER_1_THRESHOLD = 3  # Verbal Warning
TIER_2_THRESHOLD = 5  # Written Warning
TIER_3_THRESHOLD = 7  # Final Administrative Action

# =============================================================================
# DATA I/O & PERSISTENCE
# =============================================================================

def load_data():
    """
    Loads employee data from the local JSON file.
    Creates an empty ledger if the file does not exist or is corrupted.
    """
    if not os.path.exists(DATA_STORE_PATH):
        return {}
    
    try:
        with open(DATA_STORE_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("[!] ERROR: Data file is corrupted. Starting with a fresh ledger.")
        return {}
    except Exception as e:
        print(f"[!] CRITICAL I/O ERROR: {e}")
        return {}

def save_data(data):
    """
    Saves employee data to the local JSON file safely.
    """
    try:
        with open(DATA_STORE_PATH, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"[!] CRITICAL I/O ERROR: Unable to save data. {e}")

# =============================================================================
# CORE BUSINESS LOGIC & COMPLIANCE EVALUATION
# =============================================================================

def normalize_name(name_input):
    """
    Standardizes employee names to lowercase without trailing/extra spaces.
    Ensures O(1) dictionary lookups are case-insensitive and robust.
    """
    return " ".join(name_input.strip().lower().split())

def title_case_name(name_input):
    """Formats standardized names for formal packet output."""
    return name_input.title()

def get_rolling_absences(absences_list):
    """
    Filters an employee's total absences down to the rolling compliance window.
    Returns the count and a list of valid absence dictionaries.
    Time Complexity: O(n) where n is the number of logs for a specific employee.
    """
    cutoff_date = datetime.now() - timedelta(days=ROLLING_WINDOW_DAYS)
    valid_absences = []
    
    for record in absences_list:
        try:
            record_date = datetime.strptime(record['date'], "%Y-%m-%d")
            if record_date >= cutoff_date:
                valid_absences.append(record)
        except ValueError:
            # Skip records with corrupted date formats gracefully
            continue
            
    # Sort chronologically for clean output
    valid_absences.sort(key=lambda x: datetime.strptime(x['date'], "%Y-%m-%d"))
    return len(valid_absences), valid_absences

# =============================================================================
# BOILERPLATE GENERATORS FOR COPY-PASTING
# =============================================================================

def generate_tier_1_packet(employee_name, valid_absences):
    current_date = datetime.now().strftime("%B %d, %Y")
    return f"""
-------------------------------------------------------------------------------
[COPY BELOW FOR COMPLIANCE PACKET]

MEMORANDUM OF VERBAL WARNING
Date Issued: {current_date}
Employee Name: {title_case_name(employee_name)}
Subject: Attendance Policy Violation - Verbal Warning

This memorandum serves as a formal record that a verbal warning was issued to 
{title_case_name(employee_name)} on {current_date}. The employee has accrued 
{len(valid_absences)} unexcused absences within a {ROLLING_WINDOW_DAYS}-day rolling window. 

The supervisor has communicated the company's attendance expectations and informed 
the employee that further absences will result in escalated disciplinary action.

Supervisor Signature: ______________________ Date: ____________
-------------------------------------------------------------------------------
"""

def generate_tier_2_packet(employee_name, valid_absences):
    current_date = datetime.now().strftime("%B %d, %Y")
    dates_str = "\n".join([f"  - {log['date']} (Shift: {log['shift']}) - Notes: {log['notes']}" for log in valid_absences])
    
    return f"""
-------------------------------------------------------------------------------
[COPY BELOW FOR COMPLIANCE PACKET]

OFFICIAL WRITTEN WARNING
Date Issued: {current_date}
Employee Name: {title_case_name(employee_name)}
Subject: Escalated Attendance Policy Violation - Written Warning

This document serves as an Official Written Warning regarding excessive absenteeism. 
Despite prior verbal communication, {title_case_name(employee_name)} has reached 
{len(valid_absences)} absences within the {ROLLING_WINDOW_DAYS}-day compliance window.

Documented Dates of Violation:
{dates_str}

The employee is hereby formally notified that attendance must immediately improve to 
meet standard operational requirements. Failure to correct this behavior will result 
in further disciplinary action, up to and including termination of employment.

Employee Signature: ________________________ Date: ____________
Supervisor Signature: ______________________ Date: ____________
-------------------------------------------------------------------------------
"""

def generate_tier_3_packet(employee_name, valid_absences):
    current_date = datetime.now().strftime("%B %d, %Y")
    dates_str = "\n".join([f"  - {log['date']} (Shift: {log['shift']}) - Notes: {log['notes']}" for log in valid_absences])
    
    return f"""
-------------------------------------------------------------------------------
[COPY BELOW FOR COMPLIANCE PACKET]

NOTICE OF FINAL ADMINISTRATIVE ACTION
Date Issued: {current_date}
Employee Name: {title_case_name(employee_name)}
Subject: Final Disciplinary Action for Severe Attendance Violations

1. PURPOSE OF NOTICE
This packet represents a Final Administrative Action. {title_case_name(employee_name)} 
has critically violated the {ROLLING_WINDOW_DAYS}-day attendance policy by accruing 
{len(valid_absences)} unexcused absences. This notice supersedes all prior verbal and 
written warnings.

2. HISTORICAL RECORD OF VIOLATIONS
The following dates of absence have been meticulously verified against supervisor logs:
{dates_str}

3. ADMINISTRATIVE DETERMINATION
In accordance with corporate compliance frameworks, the employee has exhausted all 
probationary and corrective action phases. This document serves as the final, binding 
notice. Any subsequent attendance violation, tardiness, or failure to communicate 
will result in immediate termination of employment for cause. 

4. ACKNOWLEDGMENT
By signing below, the employee acknowledges receipt of this final warning and 
understands the severe jeopardy of their current employment status. Refusal to 
sign does not invalidate the administrative action documented herein.

Employee Signature: ________________________ Date: ____________
Witness/HR Signature: ______________________ Date: ____________
Supervisor Signature: ______________________ Date: ____________
-------------------------------------------------------------------------------
"""

# =============================================================================
# USER INTERFACE (COMMAND LINE)
# =============================================================================

def prompt_date():
    """Forces the user to enter a valid YYYY-MM-DD date."""
    while True:
        date_str = input("Enter Absence Date (YYYY-MM-DD) or 'today': ").strip()
        if date_str.lower() == 'today':
            return datetime.now().strftime("%Y-%m-%d")
        try:
            valid_date = datetime.strptime(date_str, "%Y-%m-%d")
            return valid_date.strftime("%Y-%m-%d")
        except ValueError:
            print("[!] Invalid format. Please use YYYY-MM-DD.")

def log_new_entry(data):
    """UI flow for adding a new absence record."""
    print("\n--- LOG NEW ABSENCE ENTRY ---")
    raw_name = input("Employee Full Name: ").strip()
    if not raw_name:
        print("[!] Operation cancelled. Name cannot be empty.")
        return

    emp_id = normalize_name(raw_name)
    shift = input("Shift (e.g., Morning, Night): ").strip()
    date = prompt_date()
    notes = input("Contact Verification / Notes: ").strip()

    if emp_id not in data:
        data[emp_id] = {
            "name": title_case_name(raw_name),
            "absences": []
        }
    
    data[emp_id]["absences"].append({
        "date": date,
        "shift": shift if shift else "Unspecified",
        "notes": notes if notes else "No notes provided."
    })
    
    save_data(data)
    print(f"\n[+] Success: Absence logged for {title_case_name(raw_name)} on {date}.")

def evaluate_employee(data):
    """UI flow to check thresholds and generate compliance packets."""
    print("\n--- EVALUATE EMPLOYEE THRESHOLDS ---")
    raw_name = input("Employee Full Name to evaluate: ").strip()
    emp_id = normalize_name(raw_name)

    if emp_id not in data:
        print(f"[!] No records found for employee: '{raw_name}'.")
        return

    employee_record = data[emp_id]
    count, valid_absences = get_rolling_absences(employee_record["absences"])

    print(f"\nEvaluating {employee_record['name']}...")
    print(f"Total active absences in last {ROLLING_WINDOW_DAYS} days: {count}")

    if count >= TIER_3_THRESHOLD:
        print("[!] TIER 3 STATUS TRIGGERED: Final Administrative Action")
        print(generate_tier_3_packet(employee_record['name'], valid_absences))
    elif count >= TIER_2_THRESHOLD:
        print("[!] TIER 2 STATUS TRIGGERED: Written Warning")
        print(generate_tier_2_packet(employee_record['name'], valid_absences))
    elif count >= TIER_1_THRESHOLD:
        print("[!] TIER 1 STATUS TRIGGERED: Verbal Warning")
        print(generate_tier_1_packet(employee_record['name'], valid_absences))
    else:
        print("[+] STATUS: Good Standing. No administrative action required at this time.")

def export_ledger(data):
    """Provides a summarized console view of the entire 60+ employee workforce."""
    print("\n--- DATA LEDGER SUMMARY ---")
    if not data:
        print("The ledger is currently empty.")
        return
        
    print(f"{'Employee Name'.ljust(30)} | {'Active Absences'.ljust(15)} | {'Status'}")
    print("-" * 65)
    
    for emp_id, record in data.items():
        count, _ = get_rolling_absences(record["absences"])
        if count >= TIER_3_THRESHOLD:
            status = "TIER 3 (FINAL ACTION)"
        elif count >= TIER_2_THRESHOLD:
            status = "TIER 2 (WRITTEN)"
        elif count >= TIER_1_THRESHOLD:
            status = "TIER 1 (VERBAL)"
        else:
            status = "Good Standing"
            
        print(f"{record['name'].ljust(30)} | {str(count).ljust(15)} | {status}")
    print("-" * 65)

def main_menu():
    """Primary routing wrapper ensuring the application stays active."""
    data = load_data()
    
    while True:
        print("\n" + "="*50)
        print("  ADMINISTRATIVE ASSISTANT - MAIN MENU")
        print("="*50)
        print("1. Log New Entry")
        print("2. Evaluate Employee Thresholds & Generate Packet")
        print("3. Export Data Ledger Summary")
        print("4. Exit Application")
        
        choice = input("\nSelect an option (1-4): ").strip()
        
        if choice == '1':
            log_new_entry(data)
        elif choice == '2':
            evaluate_employee(data)
        elif choice == '3':
            export_ledger(data)
        elif choice == '4':
            print("\nExiting. Data is safely stored. Goodbye!")
            sys.exit(0)
        else:
            print("[!] Invalid selection. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\n[!] Program interrupted manually. Exiting safely.")
        sys.exit(0)
