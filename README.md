# File Integrity Monitor

A lightweight command-line **File Integrity Monitor** written in Python.

This tool scans files inside a selected directory, creates SHA-256 hashes, and compares the current state with a previously saved baseline.

It can detect whether files have been:

- Added
- Modified
- Deleted

This project was built as a learning project to practice Python, hashing, filesystem operations, JSON storage, logging, and command-line interfaces.

---

## Features

- SHA-256 file hashing
- Directory scanning
- JSON baseline storage
- Detection of added files
- Detection of modified files
- Detection of deleted files
- Timestamped change logging
- Command-line folder selection
- Chunk-based file reading for better memory usage
- Uses only Python's standard library

---

## How It Works

The program creates a SHA-256 hash for every monitored file.

Example:

```text
example.txt
      ↓
SHA-256
      ↓
9f86d081884c7d659a2feaa0c55ad015...
```

On later scans, the current hashes are compared with the previously saved baseline.

The comparison logic is:

```text
Old file exists + New file exists + Hash changed
→ MODIFIED

Old file exists + New file does not exist
→ DELETED

Old file does not exist + New file exists
→ ADDED
```

The baseline is stored inside:

```text
hashes.json
```

Detected changes are also recorded inside:

```text
changes.log
```

---

## Example Output

```text
hash.txt: 2cf24dba5fb0a30e26e83b2ac5b9e29e...

File modified: hash.txt
New file added: notes.txt
File deleted: old.txt
```

Example log output:

```text
[2026-09-14 18:31:02] File modified: hash.txt
[2026-09-14 18:35:17] New file added: notes.txt
[2026-09-14 18:40:44] File deleted: old.txt
```

---

## Usage

### Requirements

- Python 3

No external packages are required.

### Run

Use the `-f` argument to specify the folder you want to monitor:

```bash
python monitor.py -f "C:/path/to/folder"
```

You can also use the long argument:

```bash
python monitor.py --folder "C:/path/to/folder"
```

Example:

```bash
python monitor.py -f "C:/Users/User/Desktop/TestFolder"
```

---

## Project Structure

```text
file-integrity-monitor/
│
├── monitor.py
├── README.md
└── .gitignore
```

The following files are generated automatically when the program runs:

```text
hashes.json
changes.log
```

These files are ignored by Git.

---

## Technologies Used

This project uses only Python's standard library.

### `hashlib`

Used to generate SHA-256 hashes for monitored files.

### `pathlib`

Used for filesystem paths and directory scanning.

### `json`

Used to store and load the file hash baseline.

### `datetime`

Used to generate timestamps for change logs.

### `argparse`

Used to accept the monitored directory from the command line.

---

## Concepts Practiced

This project helped practice:

- File Integrity Monitoring
- Cryptographic hashing
- SHA-256
- Python dictionaries
- File I/O
- Binary file reading
- Chunk-based file processing
- JSON serialization
- Baseline comparison
- Filesystem operations
- Logging
- Command-line arguments
- Basic defensive security concepts

---

## Current Limitations

The current version is intentionally simple.

- Only one baseline is stored at a time.
- Monitoring different folders with the same baseline file may cause conflicts.
- Only files directly inside the selected directory are scanned.
- Subdirectories are not scanned recursively.
- Monitoring is performed when the program is manually executed rather than continuously.

---

## Future Improvements

Possible improvements for future versions:

- Store the monitored directory inside the baseline
- Support separate baselines for different folders
- Use nested JSON structures for baseline metadata
- Recursive directory scanning
- Real-time filesystem monitoring
- Better error handling
- Configurable hash algorithms
- Improved CLI output
- Change summaries
- Ignore rules for selected files and extensions
- Separate configuration file
- Exportable reports

---

## Version

**Current Version:** `v1.0`

The core file integrity monitoring functionality is complete.

Future versions may improve baseline management and monitoring capabilities.

---

## Disclaimer

This project was created for **educational purposes and defensive security learning**.

It is intended to demonstrate basic file integrity monitoring concepts using Python.