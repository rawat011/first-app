import os

import FreeSimpleGUI as sg
from libs.file_ops import extract_zip


sg.theme('DarkGrey')

text1 = sg.Text("Select Archive")
input1 = sg.Input()
choose_file = sg.FileBrowse('Choose', key='archive_file')

text2 = sg.Text("Select Destination Folder")
input2 = sg.Input()
choose_folder = sg.FolderBrowse('Choose', key='dest_dir')

archive_button = sg.Button('Extract')

success_msg = sg.Text(key='success_msg')

exit_button = sg.Button('Exit')

layout = [
    [text1, sg.Stretch(), input1, choose_file],
    [text2, input2, choose_folder],
    [archive_button, success_msg, sg.Stretch(), exit_button]
]

window = sg.Window('Archive Extractor', layout)

while True:
    event, values = window.read()
    print(values)
    if event == sg.WIN_CLOSED or event == 'Exit':
        break
    if event == 'Extract':
        archive_file = values['archive_file']
        dest_dir = values['dest_dir']
        extract_zip(archive_file, dest_dir)

        window['success_msg'].update("Successfully Extracted Archived File")

