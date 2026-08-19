# NovaExplorer — Desktop File Manager

A cross-platform Tkinter file manager with navigation, search, metadata, bookmarks, recent files, previews, archives, and dark mode.

## Features

- Directory navigation and filesystem search
- Create, rename, copy, paste, and inspect files
- Text preview, bookmarks, and recent-file tracking
- ZIP compression and context menus
- Native file opening through the host operating system

```bash
python -m pip install -r requirements.txt
python main.py
python -m unittest -v test_filesystem.py
```

## Structure

- `filesystem.py`: testable filesystem operations
- `gui.py`: Tkinter interface and user interaction
- `main.py`: desktop entry point
- `test_filesystem.py`: temporary-directory tests

> **Warning:** deletion is permanent and does not use the operating-system trash. Test the application with disposable files first.

Tkinter ships with most Python installations. Pillow is optional and may improve image handling where supported.

## Author

**Lingareddy Dhanush**
