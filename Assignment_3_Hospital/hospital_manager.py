# ==========================================
# ASSIGNMENT 3 - HOSPITAL MANAGEMENT SYSTEM
# Fresh Code | Easy for Beginners
# ==========================================

patients = {}
doctors = {}

def pause():
    input("\nPress Enter to continue...")

# ---------------- PATIENT FUNCTIONS ----------------

def add_patient():
    print("\n--- ADD PATIENT ---")
    pid = input("Patient ID: ")
    name = input("Patient Name: ")
    age = input("Age: ")
    disease = input("Disease: ")

    patients[pid] = {
        "name": name,
        "age": age,
        "disease": disease,
        "status": "Admitted",
        "doctor": "Not Assigned"
    }

    print("Patient added successfully!")

def view_patients():
    print("\n--- PATIENT LIST ---")
    if not patients:
        print("No patients found.")
        return

    for pid, p in patients.items():
        print(f"{pid} | {p['name']} | {p['age']} | {p['disease']} | {p['status']} | Doctor: {p['doctor']}")

def search_patient():
    key = input("Enter Patient ID or Name: ").lower()
    found = False

    for pid, p in patients.items():
        if key in pid.lower() or key in p['name'].lower():
            print(f"{pid} | {p['name']} | {p['age']} | {p['disease']} | {p['status']} | Doctor: {p['doctor']}")
            found = True

    if not found:
        print("Patient not found.")

def discharge_patient():
    pid = input("Enter Patient ID to discharge: ")

    if pid in patients:
        patients[pid]["status"] = "Discharged"
        print("Patient discharged successfully!")
    else:
        print("Invalid Patient ID")

# ---------------- DOCTOR FUNCTIONS ----------------

def add_doctor():
    print("\n--- ADD DOCTOR ---")
    did = input("Doctor ID: ")
    name = input("Doctor Name: ")
    dept = input("Department: ")

    doctors[did] = {
        "name": name,
        "department": dept
    }

    print("Doctor added successfully!")

def view_doctors():
    print("\n--- DOCTOR LIST ---")
    if not doctors:
        print("No doctors found.")
        return

    for did, d in doctors.items():
        print(f"{did} | {d['name']} | {d['department']}")

def assign_doctor():
    pid = input("Patient ID: ")
    did = input("Doctor ID: ")

    if pid in patients and did in doctors:
        patients[pid]["doctor"] = doctors[did]["name"]
        print("Doctor assigned successfully!")
    else:
        print("Invalid Patient or Doctor ID")

# ---------------- MAIN MENU ----------------

def main_menu():
    while True:
        print("\n===== HOSPITAL MANAGEMENT MENU =====")
        print("1. Add Patient")
        print("2. View Patients")
        print("3. Search Patient")
        print("4. Discharge Patient")
        print("5. Add Doctor")
        print("6. View Doctors")
        print("7. Assign Doctor")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_patient()
        elif choice == "2":
            view_patients()
        elif choice == "3":
            search_patient()
        elif choice == "4":
            discharge_patient()
        elif choice == "5":
            add_doctor()
        elif choice == "6":
            view_doctors()
        elif choice == "7":
            assign_doctor()
        elif choice == "0":
            print("Program Closed Successfully")
            break
        else:
            print("Invalid choice!")

        pause()

print("Welcome to Hospital Management System")
main_menu()