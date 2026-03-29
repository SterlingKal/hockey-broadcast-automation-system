from email.mime import text
import json
import os
import shutil
from tkinter import Tk, Label, Button, OptionMenu, StringVar, Entry

DATA_FILE = "stats.json"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VISUALS_FOLDER = os.path.join(BASE_DIR, "../Visual Components")
BACKGROUND_FOLDER = "../GT Backgrounds"  # Folder where player background images are stored
BACKGROUND_TARGET = "../Visual Components/goal_popup_background.jpg"  # OBS points to this file

# Loads player statistics from the JSON file if it exists
def load_stats():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    else:
        return {}

# Saves the updated player statistics back to the JSON file
def save_stats(stats):
    with open(DATA_FILE, "w") as f:
        json.dump(stats, f, indent=2)

# Converts a number to its ordinal representation (for display purposes on the graphic)
def ordinal(n):
    if 10 <= n % 100 <= 20:
        suffix = 'th'
    else:
        suffix = {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')
    return f"{n}{suffix}"

# Generates a display name for the dropdown based on the player's jersey number and name
def get_display_name(player_key):
    player = player_stats[player_key]
    return f"#{player['number']} {player_key}"

# Splits a full name into first and last name for output formatting
def split_name(full_name):
    parts = full_name.strip().split()
    if len(parts) >= 2:
        return parts[0], " ".join(parts[1:])
    return full_name, ""

# Initialize player stats and prepare dropdown options
player_stats = load_stats()
players = sorted(player_stats.keys(), key=lambda p: player_stats[p]["number"])
display_to_key = {get_display_name(p): p for p in players}
display_names = list(display_to_key.keys())

# Set up the main application window (GUI)
root = Tk()
root.title("GT Hockey Goal Input")

# Variables for dropdowns and manual entries
goal_scorer_var = StringVar(root)
assist1_var = StringVar(root)
assist2_var = StringVar(root)

goal_name_var = StringVar(root)
assist1_name_var = StringVar(root)
assist2_name_var = StringVar(root)

manual_goal_var = StringVar(root)
manual_a1_var = StringVar(root)
manual_a2_var = StringVar(root)

goal_scorer_var.set(display_names[0] if display_names else "")
assist1_var.set("None")
assist2_var.set("None")

# Labels for columns
Label(root, text="Player").grid(row=0, column=1)
Label(root, text="Jersey #").grid(row=0, column=2)
Label(root, text="Name (for output only)").grid(row=0, column=3)
Label(root, text="Goal/Assist #").grid(row=0, column=4)

# Widgets for Goal scorer
Label(root, text="Goal Scorer").grid(row=1, column=0)
goal_dropdown = OptionMenu(root, goal_scorer_var, *display_names)
goal_dropdown.grid(row=1, column=1)
goal_jersey_entry = Entry(root, width=5)
goal_jersey_entry.grid(row=1, column=2)
goal_name_entry = Entry(root, textvariable=goal_name_var, width=25)
goal_name_entry.grid(row=1, column=3)
goal_manual_entry = Entry(root, textvariable=manual_goal_var, width=10)
goal_manual_entry.grid(row=1, column=4)

# Widgets for Assist 1
Label(root, text="Assist 1").grid(row=2, column=0)
assist1_dropdown = OptionMenu(root, assist1_var, "None", *display_names)
assist1_dropdown.grid(row=2, column=1)
assist1_jersey_entry = Entry(root, width=5)
assist1_jersey_entry.grid(row=2, column=2)
assist1_name_entry = Entry(root, textvariable=assist1_name_var, width=25)
assist1_name_entry.grid(row=2, column=3)
assist1_manual_entry = Entry(root, textvariable=manual_a1_var, width=10)
assist1_manual_entry.grid(row=2, column=4)

# Widgets for Assist 2
Label(root, text="Assist 2").grid(row=3, column=0)
assist2_dropdown = OptionMenu(root, assist2_var, "None", *display_names)
assist2_dropdown.grid(row=3, column=1)
assist2_jersey_entry = Entry(root, width=5)
assist2_jersey_entry.grid(row=3, column=2)
assist2_name_entry = Entry(root, textvariable=assist2_name_var, width=25)
assist2_name_entry.grid(row=3, column=3)
assist2_manual_entry = Entry(root, textvariable=manual_a2_var, width=10)
assist2_manual_entry.grid(row=3, column=4)

# Status label
status_label = Label(root, text="", fg="green")
status_label.grid(row=5, column=0, columnspan=5)

# Function to show temporary status messages to the user
def show_status(message, duration=3000):
    status_label.config(text=message)
    root.after(duration, lambda: status_label.config(text=""))

# Refreshes the jersey number, name, and manual goal/assist fields based on the selected players in the dropdowns
def refresh_entries():
    global player_stats
    player_stats = load_stats()

    # Goal scorer
    scorer_key = display_to_key.get(goal_scorer_var.get())
    if scorer_key and scorer_key in player_stats:
        player = player_stats[scorer_key]
        goal_jersey_entry.delete(0, 'end')
        goal_jersey_entry.insert(0, str(player.get('number', '')))
        goal_name_var.set(scorer_key)
        manual_goal_var.set(str(player.get('goals', 0) + 1))
    else:
        goal_jersey_entry.delete(0, 'end')
        goal_name_var.set("")
        manual_goal_var.set("")

    # Assist 1
    a1_key = display_to_key.get(assist1_var.get())
    if a1_key and a1_key in player_stats:
        player = player_stats[a1_key]
        assist1_jersey_entry.delete(0, 'end')
        assist1_jersey_entry.insert(0, str(player.get('number', '')))
        assist1_name_var.set(a1_key)
        manual_a1_var.set(str(player.get('assists', 0) + 1))
    else:
        assist1_jersey_entry.delete(0, 'end')
        assist1_name_var.set("")
        manual_a1_var.set("")

    # Assist 2
    a2_key = display_to_key.get(assist2_var.get())
    if a2_key and a2_key in player_stats:
        player = player_stats[a2_key]
        assist2_jersey_entry.delete(0, 'end')
        assist2_jersey_entry.insert(0, str(player.get('number', '')))
        assist2_name_var.set(a2_key)
        manual_a2_var.set(str(player.get('assists', 0) + 1))
    else:
        assist2_jersey_entry.delete(0, 'end')
        assist2_name_var.set("")
        manual_a2_var.set("")

goal_scorer_var.trace_add("write", lambda *args: refresh_entries())
assist1_var.trace_add("write", lambda *args: refresh_entries())
assist2_var.trace_add("write", lambda *args: refresh_entries())

# Function to update player statistics based on the current entries in the GUI
def update_stats():
    global player_stats
    player_stats = load_stats()

    scorer_key = display_to_key.get(goal_scorer_var.get())
    a1_key = display_to_key.get(assist1_var.get())
    a2_key = display_to_key.get(assist2_var.get())

    if scorer_key not in player_stats:
        show_status("Scorer not found.")
        return

    try:
        player_stats[scorer_key]['number'] = int(goal_jersey_entry.get())
    except:
        pass
    try:
        if a1_key in player_stats:
            player_stats[a1_key]['number'] = int(assist1_jersey_entry.get())
    except:
        pass
    try:
        if a2_key in player_stats:
            player_stats[a2_key]['number'] = int(assist2_jersey_entry.get())
    except:
        pass

    # Update goals/assists count
    if manual_goal_var.get().isdigit():
        player_stats[scorer_key]['goals'] = int(manual_goal_var.get())
    else:
        player_stats[scorer_key]['goals'] += 1
    goal_num = player_stats[scorer_key]['goals']
    goal_ord = ordinal(goal_num)

    if a1_key in player_stats:
        if manual_a1_var.get().isdigit():
            player_stats[a1_key]["assists"] = int(manual_a1_var.get())
        else:
            player_stats[a1_key]["assists"] += 1

    if a2_key in player_stats:
        if manual_a2_var.get().isdigit():
            player_stats[a2_key]["assists"] = int(manual_a2_var.get())
        else:
            player_stats[a2_key]["assists"] += 1

    # Write text files for OBS
    lines = []
    scorer_name_for_output = goal_name_var.get().strip() or scorer_key
    first, last = split_name(scorer_name_for_output)
    lines.append(f"#{player_stats[scorer_key]['number']} {first}".upper())
    lines.append(f"{last}".upper())
    lines.append(goal_ord)

    assist_lines = []
    assists_exist = False

    if assist1_var.get() != "None" and a1_key != scorer_key and a1_key in player_stats:
        a1_name_for_output = assist1_name_var.get().strip() or a1_key
        assist_lines.append(
            f"#{player_stats[a1_key]['number']} {a1_name_for_output.split()[0][0]}. {' '.join(a1_name_for_output.split()[1:])} ({player_stats[a1_key]['assists']})".upper()
        )
        assists_exist = True
    else:
        assist_lines.append("UNASSISTED")

    if assist2_var.get() != "None" and a2_key not in (scorer_key, a1_key) and a2_key in player_stats:
        a2_name_for_output = assist2_name_var.get().strip() or a2_key
        assist_lines.append(
            f"#{player_stats[a2_key]['number']} {a2_name_for_output.split()[0][0]}. {' '.join(a2_name_for_output.split()[1:])} ({player_stats[a2_key]['assists']})".upper()
        )
        assists_exist = True
    else:
        assist_lines.append("")

    if assists_exist:
        lines.append("ASSISTS:")
    else:
        lines.append("")

    lines.extend(assist_lines)

    for i, text in enumerate(lines):
        file_path = os.path.join(VISUALS_FOLDER, f"goal_line{i+1}.txt")
        with open(file_path, "w") as f:
            f.write(text)

    # Update Background
    if "photo" in player_stats[scorer_key]:
        filename = os.path.basename(player_stats[scorer_key]["photo"])
        bg_path = os.path.join(BACKGROUND_FOLDER, filename)
        if os.path.exists(bg_path):
            shutil.copy(bg_path, BACKGROUND_TARGET)

    save_stats(player_stats)
    show_status("Entered")
    refresh_entries()

refresh_entries()
Button(root, text="Enter", command=update_stats).grid(row=4, column=0, columnspan=5)

root.mainloop()