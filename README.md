# Bulk File Renamer

## 📌 Problem

Renaming multiple files manually is repetitive, time-consuming, and error-prone. When working with large batches of files (reports, exports, logs, images, etc.), applying consistent naming conventions becomes inefficient without automation.

## 💡 Solution

Bulk File Renamer is a Python automation tool that renames multiple files inside a target directory using configurable rules.

The application allows:

Adding prefixes and suffixes

Replacing text inside file names

Automatic numbering with configurable padding

Filtering by file extension

Safe execution using dry-run mode

All operations are logged for transparency and traceability.

## 🚀 Features

Batch file renaming

Prefix and suffix support

Text replacement inside filenames

Automatic numbering with configurable padding

File extension filtering

Dry-run mode (safe preview before renaming)

Detailed logging system

JSON-based configuration

Code formatting enforced with Black

Isolated virtual environment support

## 🛠 Technologies Used

Python 3

Standard Library (os, pathlib, json, logging)

Black (code formatter)

Virtual Environment (venv)

## 📂 Project Structure

![Project Screenshot](docs/images/project.png)

## ⚙ Configuration

Modify config.json to define:

Target directory

File extension filter

Prefix and suffix

Text replacement rules

Automatic numbering settings

Dry-run mode

Example:
```json

{
  "target_directory": "test_files",
  "file_extension": ".txt",
  "prefix": "document_",
  "suffix": "",
  "replace_text": "",
  "replace_with": "",
  "add_numbering": true,
  "number_padding": 3,
  "dry_run": true
}
```

## ▶ How to Run

Clone the repository:

git clone https://github.com/jhhg04/bulk-file-renamer.git


Navigate to the project directory:

cd bulk-file-renamer


Create a virtual environment:

py -m venv venv


Activate the environment (Git Bash):

source venv/Scripts/activate


Install dependencies:

pip install -r requirements.txt


Format code (optional):

python -m black .


Run the application:

python main.py


If dry_run is set to true, files will not be renamed.
Set it to false to apply changes.

## 📊 Example Console Output
file1.txt -> document_file1_001.txt
file2.txt -> document_file2_002.txt
notes.txt -> document_notes_003.txt
report.txt -> document_report_004.txt

Dry run enabled. No files were renamed.

## 📷 Demonstration
Example

### Before

![Before Screenshot](docs/images/before.png)

### After

![After Screenshot](docs/images/after.png)

### Log Output

![Log Screenshot](docs/images/log-output.png)

## 📈 Impact

This tool automates bulk file renaming tasks, improving productivity and enforcing consistent naming conventions across directories.

It reduces manual effort and minimizes human error during repetitive renaming operations.

## 🔮 Future Improvements

Command-line argument support (argparse)

Regex-based renaming rules

Interactive confirmation mode

Backup before rename option

Recursive subfolder support

Undo functionality

Unit testing integration