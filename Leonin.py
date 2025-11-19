import sys
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

data = []


def convert_height(height_input):
    """Converts height input to centimeters (smart detection for meters/cm)."""
    height_input = height_input.strip().lower().replace(" ", "")
    try:
        if height_input.endswith("m") and not height_input.endswith("cm"):
            value = float(height_input[:-1])
            return f"{value * 100:.0f} cm"
        elif height_input.endswith("cm"):
            value = float(height_input[:-2])
            return f"{value:.0f} cm"
        else:
            value = float(height_input)
            # if value is small (e.g., 1.7) treat as meters
            if value < 10:
                return f"{value * 100:.0f} cm"
            else:
                return f"{value:.0f} cm"
    except ValueError:
        return None


def show_gui(start_tab="add"):
    """Launch the Tkinter GUI (single-window layout)."""

    def validate_age_input(new_value):
        return new_value.isdigit() or new_value == ""

    def validate_gender_input(new_value):
        return new_value.upper() in ("", "M", "F")

    def clear_entries():
        entry_fullname.delete(0, tk.END)
        entry_age.delete(0, tk.END)
        entry_gender.delete(0, tk.END)
        entry_height.delete(0, tk.END)
        entry_hobbies.delete(0, tk.END)
        entry_address.delete(0, tk.END)
        entry_color.delete(0, tk.END)
        entry_edit_id.delete(0, tk.END)
        entry_delete_id.delete(0, tk.END)

    def add_record():
        fullname = entry_fullname.get().strip()
        age = entry_age.get().strip()
        gender = entry_gender.get().strip().upper()
        height_input = entry_height.get().strip()
        hobbies = entry_hobbies.get().strip()
        address = entry_address.get().strip()
        color = entry_color.get().strip()

        if not fullname:
            messagebox.showerror("Error", "Fullname is required.")
            return
        if not age.isdigit():
            messagebox.showerror("Error", "Age must be a number.")
            return
        if gender not in ("M", "F"):
            messagebox.showerror("Error", "Gender must be 'M' or 'F'.")
            return
        if not height_input:
            messagebox.showerror("Error", "Height is required.")
            return

        height_cm = convert_height(height_input)
        if height_cm is None:
            messagebox.showerror("Error", "Invalid height format. Example: 170 or 1.7m")
            return

        person = {
            "Fullname": fullname,
            "Age": age,
            "Gender": gender,
            "Height": height_cm,
            "Hobbies": hobbies,
            "Address": address,
            "Favorite Color": color,
            "DateTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        data.append(person)
        messagebox.showinfo("Success", f"Added: {fullname}")
        clear_entries()
        refresh_view_records()

    def edit_record_gui():
        if not data:
            messagebox.showinfo("Info", "No records to edit.")
            return

        try:
            record_id = int(entry_edit_id.get().strip())
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid ID number.")
            return

        index = record_id - 1
        if not (0 <= index < len(data)):
            messagebox.showerror("Error", "Invalid record ID.")
            return

        fullname = entry_fullname.get().strip()
        age = entry_age.get().strip()
        gender = entry_gender.get().strip().upper()
        height_input = entry_height.get().strip()
        hobbies = entry_hobbies.get().strip()
        address = entry_address.get().strip()
        color = entry_color.get().strip()

        if not fullname:
            messagebox.showerror("Error", "Fullname is required.")
            return
        if not age.isdigit():
            messagebox.showerror("Error", "Age must be a number.")
            return
        if gender not in ("M", "F"):
            messagebox.showerror("Error", "Gender must be 'M' or 'F'.")
            return

        height_cm = convert_height(height_input)
        if height_cm is None:
            messagebox.showerror("Error", "Invalid height format. Example: 170 or 1.7m")
            return

        data[index] = {
            "Fullname": fullname,
            "Age": age,
            "Gender": gender,
            "Height": height_cm,
            "Hobbies": hobbies,
            "Address": address,
            "Favorite Color": color,
            "DateTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        messagebox.showinfo("Updated", f"Record ID {record_id} updated successfully.")
        clear_entries()
        refresh_view_records()

    def delete_record_gui():
        if not data:
            messagebox.showinfo("Info", "No records to delete.")
            return

        try:
            record_id = int(entry_delete_id.get().strip())
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid ID number.")
            return

        index = record_id - 1
        if 0 <= index < len(data):
            removed = data.pop(index)
            messagebox.showinfo("Deleted", f"Record '{removed['Fullname']}' deleted.")
            entry_delete_id.delete(0, tk.END)
            refresh_view_records()
        else:
            messagebox.showerror("Error", "Invalid ID entered.")

    def refresh_view_records():
        text_view.config(state=tk.NORMAL)
        text_view.delete(1.0, tk.END)

        if not data:
            text_view.insert(tk.END, "No records found.")
        else:
            for i, person in enumerate(data, 1):
                text_view.insert(tk.END, f"ID: {i} | {person['DateTime']}\n")
                text_view.insert(tk.END, f"Fullname: {person['Fullname']}\n")
                text_view.insert(tk.END, f"Age: {person['Age']}\n")
                text_view.insert(tk.END, f"Gender: {person['Gender']}\n")
                text_view.insert(tk.END, f"Height: {person['Height']}\n")
                text_view.insert(tk.END, f"Address: {person['Address']}\n")
                text_view.insert(tk.END, f"Favorite Color: {person.get('Favorite Color','')}\n")
                text_view.insert(tk.END, f"Hobbies: {person['Hobbies']}\n")
                text_view.insert(tk.END, "-" * 40 + "\n")

        text_view.config(state=tk.DISABLED)

    def quit_gui():
        root.destroy()

    root = tk.Tk()
    root.title("Personal Management")
    root.geometry("750x700")
    root.configure(bg="#360387")
    root.resizable(False, False)

    form_frame = tk.Frame(root, bg="#360387")
    form_frame.pack(pady=10)

    tk.Label(form_frame, text="Fullname:", bg="#360387", fg="white").grid(row=0, column=0, sticky="e", padx=8, pady=6)
    entry_fullname = tk.Entry(form_frame, width=50)
    entry_fullname.grid(row=0, column=1, padx=8, pady=6)

    tk.Label(form_frame, text="Age:", bg="#360387", fg="white").grid(row=1, column=0, sticky="e", padx=8, pady=6)
    vcmd_age = (root.register(validate_age_input), "%P")
    entry_age = tk.Entry(form_frame, width=50, validate="key", validatecommand=vcmd_age)
    entry_age.grid(row=1, column=1, padx=8, pady=6)

    tk.Label(form_frame, text="Gender (M/F):", bg="#360387", fg="white").grid(row=2, column=0, sticky="e", padx=8, pady=6)
    vcmd_gender = (root.register(validate_gender_input), "%P")
    entry_gender = tk.Entry(form_frame, width=50, validate="key", validatecommand=vcmd_gender)
    entry_gender.grid(row=2, column=1, padx=8, pady=6)

    tk.Label(form_frame, text="Height (cm/m):", bg="#360387", fg="white").grid(row=3, column=0, sticky="e", padx=8, pady=6)
    entry_height = tk.Entry(form_frame, width=50)
    entry_height.grid(row=3, column=1, padx=8, pady=6)

    tk.Label(form_frame, text="Hobbies:", bg="#360387", fg="white").grid(row=4, column=0, sticky="e", padx=8, pady=6)
    entry_hobbies = tk.Entry(form_frame, width=50)
    entry_hobbies.grid(row=4, column=1, padx=8, pady=6)

    tk.Label(form_frame, text="Address:", bg="#360387", fg="white").grid(row=5, column=0, sticky="e", padx=8, pady=6)
    entry_address = tk.Entry(form_frame, width=50)
    entry_address.grid(row=5, column=1, padx=8, pady=6)

    # >>> Favorite Color GUI field (fixed - ensure this exists)
    tk.Label(form_frame, text="Favorite Color:", bg="D62", fg="white").grid(row=6, column=0, sticky="e", padx=8, pady=6)
    entry_color = tk.Entry(form_frame, width=50)
    entry_color.grid(row=6, column=1, padx=8, pady=6)

    btn_frame = tk.Frame(root, bg="#360387")
    btn_frame.pack(pady=10)

    tk.Button(btn_frame, text="Save", command=add_record, width=15).grid(row=0, column=0, padx=20)
    tk.Button(btn_frame, text="Edit", command=edit_record_gui, width=15).grid(row=0, column=1, padx=20)
    tk.Button(btn_frame, text="View All", command=refresh_view_records, width=15).grid(row=0, column=2, padx=20)
    tk.Button(btn_frame, text="Exit", command=quit_gui, width=15).grid(row=0, column=3, padx=20)

    text_view = tk.Text(root, width=90, height=18, state=tk.DISABLED, font=("Arial", 10))
    text_view.pack(padx=10, pady=10)

    manage_frame = tk.Frame(root, bg="#360387")
    manage_frame.pack(pady=10)

    tk.Label(manage_frame, text="Delete ID:", bg="#360387", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=6, pady=5)
    entry_delete_id = tk.Entry(manage_frame, width=10)
    entry_delete_id.grid(row=0, column=1, padx=6, pady=5)

    tk.Button(manage_frame, text="Delete", command=delete_record_gui, bg="#360387", fg="white", width=10).grid(row=0, column=2, padx=8)

    tk.Label(manage_frame, text="Edit ID:", bg="#360387", fg="white", font=("Arial", 10, "bold")).grid(row=1, column=0, padx=6, pady=5)
    entry_edit_id = tk.Entry(manage_frame, width=10)
    entry_edit_id.grid(row=1, column=1, padx=6, pady=5)

    tk.Button(manage_frame, text="Edit", command=edit_record_gui, bg="#360387", fg="white", width=10).grid(row=1, column=2, padx=8)

    if start_tab == "view":
        refresh_view_records()

    root.mainloop()


def main():
    print("Welcome to the Record Management System")
    print("Choices: A = Add, V = View, E = Edit, D = Delete, G = GUI, Q = Quit")
#D21
    while True:
        choice = input("Enter choice (A/V/E/D/G/Q): ").strip().upper()

        if choice == "G":
            show_gui("add")

        elif choice == "A":
            fullname = input("Enter Fullname: ").strip()
            age = input("Enter Age: ").strip()
            if not age.isdigit():
                print("Age must be a number.")
                continue
            gender = input("Enter Gender (M/F): ").strip().upper()
            if gender not in ("M", "F"):
                print("Gender must be 'M' or 'F'.")
                continue
            height_input = input("Enter Height (cm or m): ").strip()
            hobbies = input("Enter Hobbies: ").strip()
            address = input("Enter Address: ").strip()
            color = input("Enter Favorite Color: ").strip()

            height_cm = convert_height(height_input)
            if height_cm is None:
                print("Invalid height format.")
                continue

            data.append({
                "Fullname": fullname,
                "Age": age,
                "Gender": gender,
                "Height": height_cm,
                "Hobbies": hobbies,
                "Address": address,
                "Favorite Color": color,
                "DateTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            print(f"Added: {fullname}")

        elif choice == "V":
            if not data:
                print("No records found.")
            else:
                for i, person in enumerate(data, 1):
                    print(f"ID: {i} | {person['DateTime']}")
                    print(f"Fullname: {person['Fullname']}")
                    print(f"Age: {person['Age']}")
                    print(f"Gender: {person['Gender']}")
                    print(f"Height: {person['Height']}")
                    print(f"Address: {person['Address']}")
                    print(f"Favorite Color: {person.get('Favorite Color', '')}")
                    print(f"Hobbies: {person['Hobbies']}")
                    print("-" * 40)

        elif choice == "E":
            if not data:
                print("No records to edit.")
                continue
            try:
                idx = int(input("Enter record ID to edit: ")) - 1
                if 0 <= idx < len(data):
                    fullname = input(f"Enter new Fullname ({data[idx]['Fullname']}): ").strip() or data[idx]['Fullname']
                    age = input(f"Enter new Age ({data[idx]['Age']}): ").strip() or data[idx]['Age']
                    gender = input(f"Enter new Gender ({data[idx]['Gender']}): ").strip().upper() or data[idx]['Gender']
                    height_input = input(f"Enter new Height ({data[idx]['Height']}): ").strip() or data[idx]['Height']
                    hobbies = input(f"Enter new Hobbies ({data[idx]['Hobbies']}): ").strip() or data[idx]['Hobbies']
                    address = input(f"Enter new Address ({data[idx]['Address']}): ").strip() or data[idx]['Address']
                    color = input(f"Enter new Favorite Color ({data[idx].get('Favorite Color','')}): ").strip() or data[idx].get('Favorite Color', '')

                    height_cm = convert_height(height_input)
                    if height_cm is None:
                        print("Invalid height format.")
                        continue

                    data[idx] = {
                        "Fullname": fullname,
                        "Age": age,
                        "Gender": gender,
                        "Height": height_cm,
                        "Hobbies": hobbies,
                        "Address": address,
                        "Favorite Color": color,
                        "DateTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    print(f"Record {idx+1} updated successfully.")
                else:
                    print("Invalid ID.")
            except ValueError:
                print("Invalid input.")

        elif choice == "D":
            try:
                idx = int(input("Enter record ID to delete: ")) - 1
                if 0 <= idx < len(data):
                    removed = data.pop(idx)
                    print(f"Deleted: {removed['Fullname']}")
                else:
                    print("Invalid ID.")
            except ValueError:
                print("Invalid input.")

        elif choice == "Q":
            print("Goodbye!")
            sys.exit()

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()

