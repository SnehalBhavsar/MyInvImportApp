# My Desktop Application

A simple Python desktop application built with PySimpleGUI featuring a menu bar with multiple options.

## Features

- **File Menu**: New, Open, Save, Exit
- **Edit Menu**: Undo, Redo, Cut, Copy, Paste
- **View Menu**: Zoom In, Zoom Out, Reset Zoom
- **Help Menu**: About, Documentation

## Installation

1. Make sure you have Python 3.7+ installed
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running the Application

```
python main.py
```

## Menu Navigation

- Click on any menu item to see its functionality
- File menu allows you to create, open, and save text files
- Other menus demonstrate how to structure menu items in PySimpleGUI

## Customization

You can customize the application by:
- Modifying the menu structure in the `menu_def` list
- Changing the theme by replacing `sg.theme('DarkBlue3')` with other available themes
- Adding more functionality to event handlers
