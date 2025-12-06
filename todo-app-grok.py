# todo_app_with_checkboxes.py
from pathlib import Path
import FreeSimpleGUI as sg

# ========================= CONFIG =========================
TODO_FILE = Path("files/todo_list.txt")
TODO_FILE.parent.mkdir(parents=True, exist_ok=True)

# Each item is now a dict: {"text": "...", "done": False}
def load_todos():
    if not TODO_FILE.exists():
        return []
    items = []
    for line in TODO_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        done = line.startswith("✓ ")
        text = line[2:] if done else line
        items.append({"text": text, "done": done})
    return items

def save_todos(todos):
    lines = []
    for item in todos:
        prefix = "✓ " if item["done"] else ""
        lines.append(prefix + item["text"])
    TODO_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")

# ========================= GUI =========================
def create_row(item, idx):
    checkbox = sg.Checkbox(
        '',
        key=f'-CHECK-{idx}-',
        default=item["done"],
        enable_events=True,
        pad=(5, 4)
    )
    text_color = 'gray60' if item["done"] else 'lightcyan'   # ← completed = gray
    text = sg.Text(
        item["text"],
        key=f'-TEXT-{idx}-',
        text_color=text_color,
        expand_x=True,
        pad=(0, 4)
    )
    delete_btn = sg.Button(
        '✕',
        key=f'-DEL-{idx}-',
        size=(3,1),
        button_color=('white', 'firebrick'),
        pad=(10, 4)
    )
    return [checkbox, text, sg.Stretch(), delete_btn]

def refresh_list(window, todos):
    rows = [create_row(item, i) for i, item in enumerate(todos)]
    window['-TODO_COLUMN-'].update(rows)
    window['-TODO_COLUMN-'].contents_changed()
    window.refresh()

# ========================= LAYOUT =========================
layout = [
    [sg.Text("New Item:"), sg.Input(key='-NEW-', expand_x=True, enable_events=True),
     sg.Button("Add", bind_return_key=True)],
    [sg.HorizontalSeparator()],
    [sg.Column(
        [],
        key='-TODO_COLUMN-',
        scrollable=True,
        vertical_scroll_only=True,
        expand_x=True,
        expand_y=True,
        size=(None, 500),
        background_color='#2c3e50'
    )],
    [sg.Button("Remove Done"), sg.Stretch(), sg.Button("Exit")]
]

window = sg.Window("To Do List", layout, finalize=True)

# Initial load
todos = load_todos()
refresh_list(window, todos)

# ========================= MAIN LOOP =========================
while True:
    event, values = window.read()

    if event in (sg.WIN_CLOSED, "Exit"):
        break

    # ── ADD NEW ITEM ──
    if event in ("Add", "-NEW-"):
        new_text = values["-NEW-"].strip()
        if new_text:
            todos.append({"text": new_text, "done": False})
            window["-NEW-"].update("")
            refresh_list(window, todos)
            save_todos(todos)

    # ── TOGGLE CHECKBOX ──
    if event and event.startswith("-CHECK-"):
        idx = int(event.split("-")[2])
        todos[idx]["done"] = values[event]          # True/False from checkbox
        # Update text color
        color = 'gray60' if todos[idx]["done"] else 'lightcyan'
        window[f'-TEXT-{idx}-'].update(text_color=color)
        save_todos(todos)

    # ── DELETE SINGLE ITEM ──
    if event and event.startswith("-DEL-"):
        idx = int(event.split("-")[2])
        todos.pop(idx)
        refresh_list(window, todos)
        save_todos(todos)

    # ── REMOVE ALL DONE ITEMS ──
    if event == "Remove Done":
        todos = [item for item in todos if not item["done"]]
        refresh_list(window, todos)
        save_todos(todos)

window.close()