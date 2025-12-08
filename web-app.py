TODO_LIST_FILE="todo_list.txt"

import streamlit as st
from libs.file_ops import *

st.title("My ToDo App")
st.subheader("This is my first web app")

todos = read_todo_list(TODO_LIST_FILE)

def add_todo():
    todo_item = st.session_state['todo'] + '\n'
    todos.append(todo_item)
    write_todo_list(TODO_LIST_FILE, todos)

for todo in todos:
    st.checkbox(todo)

input_box = st.text_input("", placeholder='Add a todo', key='todo', on_change=add_todo)

st.session_state