# Python Notes Manager

A simple command-line application built with Python for creating, managing, searching, and organizing personal notes.

## Features

- Add new notes.
- View all saved notes.
- View detailed note information.
- Search notes by title.
- Edit existing notes.
- Delete notes.
- Automatically save notes to JSON.
- Track note creation and update timestamps.
- Automatically generate unique note IDs.

## Requirements

- Python 3.8 or higher.
- No external libraries required.

## Project Structure

```text
python-notes-manager/
├── app.py
├── notes.json
└── README.md
```

## Installation

Clone this repository:

```bash
git clone https://github.com/pradipta-web/python-notes-manager.git
```

Navigate to the project directory:

```bash
cd python-notes-manager
```

## Usage

Run the application:

```bash
py app.py
```

## Available Options

| Option | Description |
|---|---|
| 1 | Add a new note |
| 2 | View all notes |
| 3 | View note details |
| 4 | Search notes |
| 5 | Edit a note |
| 6 | Delete a note |
| 7 | Exit the application |

## Data Storage

All notes are automatically stored in `notes.json`.

The application uses JSON to preserve notes between sessions.

## Technologies

- Python
- JSON
- Datetime
- OS

## License

This project is licensed under the MIT License.

## Author

**Kinervaaa**
