

import FreeSimpleGUI as sg
label1 = sg.Text("Enter feet")
input1 = sg.Input()

label2 = sg.Text("Enter inches")
input2 = sg.Input(key='favorite_person')

button1 = sg.Button("Submit")

label3 = sg.Text("Who is your favourite person?")
radio1 = sg.Radio("Vishwanath", "Radio button 1")
radio2 = sg.Radio("Natasha", "Radio button 1")
radio3 = sg.Radio("Viraj", "Radio button 1")
radio4 = sg.Radio("Abhimanyu", "Radio button 1")
label4 = sg.Text("Who is your favourite person. Enter the name")
input3 = sg.InputText(tooltip="Who is the oldest person?", key='oldest')
button2 = sg.Button("Submit")

window = sg.Window(title="Convertor",
                   layout=[[label3],[radio1, radio2, radio3, radio4], [input3],[button1]],
                   font=('Helvetica', 20)
                   )
event, values = window.read()

print(event)
print(values)

window.close()