import PySimpleGUI as sg

# Set the theme
sg.theme('DarkBlue3')

# Define the menu
menu_def = [
    ['&File', ['&New', '&Open', '&Save', '---', 'E&xit']],
    ['&Edit', ['&Undo', '&Redo', '---', 'Cu&t', '&Copy', '&Paste']],
    ['&View', ['&Zoom In', '&Zoom Out', '&Reset Zoom']],
    ['&Help', ['&About', '&Documentation']]
]

# Define the layout
layout = [
    [sg.Menu(menu_def, tearoff=False)],
    [sg.Text('Welcome to My Desktop Application', size=(40, 1), font=('Arial', 14, 'bold'))],
    [sg.Multiline(size=(50, 15), key='-OUTPUT-', disabled=True)],
    [sg.Button('Clear'), sg.Button('Exit')]
]

# Create the window
window = sg.Window('My Desktop Application', layout)

# Event loop
while True:
    event, values = window.read()
    
    # Handle window close
    if event == sg.WINDOW_CLOSED or event == 'Exit' or event == 'E&xit':
        break
    
    # Handle menu events
    if event == '&New':
        window['-OUTPUT-'].update('')
        sg.popup('New file created', title='Info')
    
    elif event == '&Open':
        file = sg.popup_get_file('Open file', file_types=(('Text Files', '*.txt'), ('All Files', '*.*'),))
        if file:
            try:
                with open(file, 'r') as f:
                    content = f.read()
                window['-OUTPUT-'].update(content)
                sg.popup(f'File opened: {file}', title='Info')
            except Exception as e:
                sg.popup_error(f'Error opening file: {e}', title='Error')
    
    elif event == '&Save':
        file = sg.popup_get_file('Save file', save_as=True, file_types=(('Text Files', '*.txt'), ('All Files', '*.*'),))
        if file:
            try:
                with open(file, 'w') as f:
                    f.write(values['-OUTPUT-'])
                sg.popup(f'File saved: {file}', title='Info')
            except Exception as e:
                sg.popup_error(f'Error saving file: {e}', title='Error')
    
    elif event == '&Undo':
        sg.popup('Undo functionality not implemented', title='Info')
    
    elif event == '&Redo':
        sg.popup('Redo functionality not implemented', title='Info')
    
    elif event == 'Cu&t':
        sg.popup('Cut functionality not implemented', title='Info')
    
    elif event == '&Copy':
        sg.popup('Copy functionality not implemented', title='Info')
    
    elif event == '&Paste':
        sg.popup('Paste functionality not implemented', title='Info')
    
    elif event == '&Zoom In':
        sg.popup('Zoom In not implemented', title='Info')
    
    elif event == '&Zoom Out':
        sg.popup('Zoom Out not implemented', title='Info')
    
    elif event == '&Reset Zoom':
        sg.popup('Zoom reset not implemented', title='Info')
    
    elif event == '&About':
        sg.popup('My Desktop Application v1.0\n\nA simple PySimpleGUI application', title='About')
    
    elif event == '&Documentation':
        sg.popup('Documentation:\n\nFile: Create, open, and save files\nEdit: Edit text content\nView: Control zoom levels\nHelp: Get help and documentation', title='Documentation')
    
    elif event == 'Clear':
        window['-OUTPUT-'].update('')

# Close the window
window.close()
