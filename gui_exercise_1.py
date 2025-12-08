import FreeSimpleGUI as sg
from libs.convertor import convert

sg.theme('black')

feet = sg.Text('Feet')
input_1 = sg.Input(key='Feet')
inches = sg.Text('Inches')
input_2 = sg.Input(key='Inches')

button_cal = sg.Button('Calculate', key='button_cal', bind_return_key=True)
text_meter = sg.Text(key='text_meter')
exit_button = sg.Button('Exit')

layout = [[feet, sg.Stretch(), input_1], [inches, input_2], [button_cal, text_meter, sg.Stretch(),  exit_button]]

window = sg.Window('Convert to Meters', layout)

while True:
    event, values = window.read()
    if event == sg.WIN_CLOSED or event == 'Exit':
        break
    if event == 'button_cal':
        try:
            feet, inches = float(values['Feet']), float(values['Inches'])
            meters = convert(feet, inches)
            meters_text = f"{meters} m"
            window['text_meter'].update(value=meters_text)

        except ValueError:
            sg.popup("Please provide two numbers")


