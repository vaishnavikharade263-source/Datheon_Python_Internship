# File Organiser

A Python script that sorts the files in a folder into category subfolders based on their file extension.

## What it does

The script looks at every file in the chosen folder, reads its extension, and moves the file into a matching folder:

| Folder | Extensions |
|---|---|
| archive | zip |
| codes | html, java, py |
| document | accdb, xlsx, pdf, pptx, txt, docx |
| image | bmp, jxr, jpg, png, tif, webp |
| others | anything else, including files with no extension |

Folders are created automatically if they don't exist.

## How to run

1. Open `organizer.py` and set `folder` to the path of the folder you want to sort.
2. Run the script with `python organizer.py`.
3. Check the folder. Each file should be in its category folder.

Always test on a copy of your folder first, because files are moved, not copied.

## What I learned

- Using `os.scandir` to loop through files and `is_file()` to skip folders
- Getting a file extension with `rfind` and slicing, and converting it to lowercase
- Using a dictionary to map extensions to folder names
- Creating folders with `os.makedirs` and `exist_ok=True`
- Moving files with `shutil.move`
- Writing results to a CSV file with `csv.writer`
