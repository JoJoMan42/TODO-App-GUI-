import FreeSimpleGUI as sg
import functions
import time

sg.theme("LightBrown9")

clock = sg.Text('',key='clock')
label = sg.Text("Write here nigga")

#layer1
inputBox = sg.InputText(tooltip="Enter todo", key = 'TODO')
add_button = sg.Button("Add")

#layer2
listBox = sg.Listbox(values=functions.get_todos() , key = 'List',
                     enable_events=True , size = [45,10])
edit_button = sg.Button("Edit")
complete_button = sg.Button("Complete")

#layer3
exit_button = sg.Button("Exit")

layout=[[clock],
        [label], 
        [inputBox , add_button], 
        [listBox, edit_button , complete_button],
        [exit_button]]

#Final Layer
window = sg.Window("Potty App" , layout, font=('comic-sans' , 20))


while True:
    event , values = window.read(timeout=200)#without timeout, it will run only on events, 200ms
    window["clock"].update(value=time.strftime("%b %d, %Y %H:%M:%S"))

    match event:
        case "Add":
            todos = functions.get_todos()
            new_todos = values['TODO'] + "\n" 
            todos.append(new_todos)
            functions.write_todos(todos)
            window['List'].update(values=todos)


        case "Edit":
            try:
                todo_to_edit = values['List'][0]
                new_todo = values['TODO']

                todos = functions.get_todos()
                index = todos.index(todo_to_edit)
                todos[index] = new_todo + "\n"
                functions.write_todos(todos)
                window['List'].update(values=todos)
            except IndexError:
                sg.popup("Edit field cannot be empty", font=("Comic-sans" , 15))
        
        case "List":
            window['TODO'].update(value=values['List'][0])

        case "Complete":
            try:
                completed_todos = values['List'][0]
                todos = functions.get_todos()
                todos.remove(completed_todos)
                functions.write_todos(todos)
                window['List'].update(values=todos)
                window['TODO'].update(value = "")
            except IndexError:
                sg.popup("Complete field cannot be empty", font=("Comic-sans" , 15))

        case sg.WINDOW_CLOSED:
            break

        case "Exit": 
            break

print('bye')
window.close()
