TODO_LIST_FILE="todo_list.txt"


import FreeSimpleGUI as sg
from libs.file_ops import *
import time
import os

if not os.path.exists(TODO_LIST_FILE):
    with open(TODO_LIST_FILE, "w") as f:
        pass

sg.theme('Topanga')

def get_todo_list():
    todos = read_todo_list(TODO_LIST_FILE)
    todos_items = [item.strip() for item in todos]
    return todos_items

todo_items = get_todo_list()

layout = [
   [sg.Text('',key='time')],
   [sg.Text("New Item:"), sg.Input(key='-NEW-', expand_x=True, do_not_clear=False),
    sg.Button('Add', bind_return_key=True)],
   [sg.HorizontalSeparator()],
   [sg.Text("To-Do List")],
   [sg.Listbox(
       values=todo_items,
       key='-TODO_LIST-',
       enable_events=True,
       size=(60, 10),
       select_mode=sg.LISTBOX_SELECT_MODE_SINGLE,
       background_color='#2c3e50',
       text_color='turquoise',
       highlight_background_color='#4a6572',
       font=('Helvetica', 11)
   )],
   [sg.Button('Remove', tooltip='Mark Completed'), sg.Stretch(), sg.Button('Exit')]
]

window = sg.Window(
    title="To Do List",
    layout=layout,
    finalize=True,
    return_keyboard_events=True
)


while True:
    event, values = window.read(timeout=500)
    window['time'].update(time.strftime('%d-%m-%y %H:%M:%S'))
    if event in (sg.WIN_CLOSED, 'Exit'):
        break
    if event == 'Add':
        new_item = values['-NEW-']
        if new_item != "":
            todo_items.append(values['-NEW-'])
            window['-NEW-'].update('')
            window['-TODO_LIST-'].update(values=todo_items)
            write_todo_list(TODO_LIST_FILE, [i+'\n' for i in todo_items])
        else:
            sg.popup('Provide something', font=('Helvetica', 20))
    if 'Remove' == event:
        selected = values['-TODO_LIST-']
        if selected:
            todo_items.remove(selected[0])
            window['-TODO_LIST-'].update(values=todo_items)
            write_todo_list(TODO_LIST_FILE, [i+'\n' for i in todo_items])


