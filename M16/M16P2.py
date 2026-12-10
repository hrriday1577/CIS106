# M16P2 - Tuition calculator with a Tkinter input window that also
# saves every result to a file. If the file does not exist it is
# created with a header; if it exists the new results are appended.
import os
from tkinter import Tk, Label, Entry, Button, Text, END

IN_DISTRICT_RATE = 250.00
OUT_DISTRICT_RATE = 550.00
RESULTS_FILE = "tuition_results.txt"
HEADER = f"{'Last Name':<14}{'Credits':>8}{'Code':>6}{'Tuition':>14}"

# Running totals kept in a dictionary so the functions can update them
totals = {"tuition": 0.0, "students": 0}


def calc_tuition(credit_hours, district_code):
    """Return the tuition owed for the credit hours and district code."""
    if district_code == "I":
        return credit_hours * IN_DISTRICT_RATE
    return credit_hours * OUT_DISTRICT_RATE


def format_student_line(last_name, credit_hours, district_code, tuition):
    """Return one aligned line of output for a student."""
    return (f"{last_name:<14}{credit_hours:>8}{district_code:>6}"
            f"{tuition:>14,.2f}")


def save_result(line):
    """Append a result line to the file, creating it with a header first
    if it does not exist yet. Returns a message saying which happened."""
    if os.path.exists(RESULTS_FILE):
        results_file = open(RESULTS_FILE, "a")
        results_file.write(line + "\n")
        results_file.close()
        return f"Appended to {RESULTS_FILE}."
    results_file = open(RESULTS_FILE, "w")
    results_file.write(HEADER + "\n" + "-" * 42 + "\n")
    results_file.write(line + "\n")
    results_file.close()
    return f"Created {RESULTS_FILE} and saved."


def add_student():
    """Read the input boxes, compute tuition, show it and save it."""
    last_name = last_name_entry.get().strip()
    district_code = district_entry.get().strip().upper()
    try:
        credit_hours = int(credit_entry.get())
    except ValueError:
        message_label.config(text="Credit hours must be a whole number.")
        return
    if last_name == "" or district_code == "":
        message_label.config(text="Please fill in every box.")
        return

    tuition = calc_tuition(credit_hours, district_code)
    totals["tuition"] = totals["tuition"] + tuition
    totals["students"] = totals["students"] + 1

    line = format_student_line(last_name, credit_hours, district_code, tuition)
    results_text.insert(END, line + "\n")
    print(line)
    file_message = save_result(line)
    print(file_message)
    total_label.config(text=f"Students: {totals['students']}     "
                            f"Total tuition owed: ${totals['tuition']:,.2f}")
    message_label.config(text=f"Added {last_name}. {file_message}")
    clear_inputs()


def show_saved_file():
    """Print everything currently saved in the results file."""
    if os.path.exists(RESULTS_FILE):
        results_file = open(RESULTS_FILE, "r")
        print("\nContents of " + RESULTS_FILE + ":")
        print(results_file.read())
        results_file.close()
    else:
        print(RESULTS_FILE + " does not exist yet.")


def clear_inputs():
    """Empty the input boxes so the next student can be entered."""
    last_name_entry.delete(0, END)
    credit_entry.delete(0, END)
    district_entry.delete(0, END)
    last_name_entry.focus()


# ---- Build the input window ----
window = Tk()
window.title("Tuition Calculator - Saves to File")
window.geometry("560x440")

Label(window, text="Last name:").grid(row=0, column=0, sticky="e", padx=5, pady=4)
last_name_entry = Entry(window, width=25)
last_name_entry.grid(row=0, column=1, sticky="w")

Label(window, text="Credit hours:").grid(row=1, column=0, sticky="e", padx=5, pady=4)
credit_entry = Entry(window, width=10)
credit_entry.grid(row=1, column=1, sticky="w")

Label(window, text="District code (I or O):").grid(row=2, column=0, sticky="e", padx=5, pady=4)
district_entry = Entry(window, width=5)
district_entry.grid(row=2, column=1, sticky="w")

Button(window, text="Add Student", width=14, command=add_student).grid(row=3, column=0, pady=8)
Button(window, text="Show Saved File", width=16, command=show_saved_file).grid(row=3, column=1, sticky="w")

message_label = Label(window, text="Enter a student and click Add Student.")
message_label.grid(row=4, column=0, columnspan=2)

results_text = Text(window, width=48, height=10, font=("Courier New", 10))
results_text.grid(row=5, column=0, columnspan=2, padx=10, pady=5)
results_text.insert(END, HEADER + "\n" + "-" * 42 + "\n")
print(HEADER)

total_label = Label(window, text="Students: 0     Total tuition owed: $0.00")
total_label.grid(row=6, column=0, columnspan=2)

# Bring the window in front of the editor so the user sees it right away
window.lift()
window.attributes("-topmost", True)
window.after(1000, lambda: window.attributes("-topmost", False))
last_name_entry.focus_force()
window.mainloop()
