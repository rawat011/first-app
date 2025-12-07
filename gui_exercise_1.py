import FreeSimpleGUI as sg
from libs.convertor import convert

sg.theme('Dark Green 7')

feet = sg.Text('Feet')
input_1 = sg.Input(key='Feet')
inches = sg.Text('Inches')
input_2 = sg.Input(key='Inches')

button_cal = sg.Button('Calculate', key='button_cal', bind_return_key=True)
text_meter = sg.Text('Meters', key='text_meter')

layout = [[feet, input_1], [inches, input_2], [button_cal, text_meter]]

window = sg.Window('Convert to Meters', layout)

while True:
    event, values = window.read()
    if event == sg.WIN_CLOSED:
        break
    if event == 'button_cal':
        feet, inches = float(values['Feet']), float(values['Inches'])
        meters = convert(feet, inches)
        meters_text = f"{meters} m"
        window['text_meter'].update(value=meters_text)


