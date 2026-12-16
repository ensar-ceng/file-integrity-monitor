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
- Recursive directory scanning (files keyed by relative path)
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
[!] ADDED    notes.txt
[!] DELETED  old.txt
[!] MODIFIED sub/hash.txt
```

Example log output:

```text
[2026-09-14 18:31:02] ADDED: notes.txt
[2026-09-14 18:31:02] DELETED: old.txt
[2026-09-14 18:31:02] MODIFIED: sub/hash.txt
```

---

## Usage

### Requirements

- Python 3.10+

No external packages are required.

### Run

```bash
python monitor.py -f "C:/path/to/folder"
```

The first run creates the baseline; later runs compare against it, print and log the changes, then update the baseline.

| Option | Default | Description |
|---|---|---|
| `-f, --folder` | required | Folder to monitor (scanned recursively) |
| `-b, --baseline` | `hashes.json` | Baseline file; use one per monitored folder |
| `-l, --log` | `changes.log` | Change log file |
| `--no-recursive` | off | Only scan the top-level folder |
| `--init` | off | Recreate the baseline without comparing |

Example with a separate baseline per folder:

```bash
python monitor.py -f "C:/Users/User/Desktop/TestFolder" -b testfolder.json
```

### Tests

```bash
pip install pytest
python -m pytest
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

- Monitoring is performed when the program is run, not continuously.
- Only content changes are detected; permission and ownership changes are not.

---

## Future Improvements

- Real-time filesystem monitoring (e.g. `watchdog`)
- Store the monitored directory and metadata inside the baseline
- Ignore rules for selected files and extensions
- Permission/ownership change detection
- Exportable reports

---

## Version

**Current Version:** `v1.1` (recursive scanning, configurable baseline/log paths, tests and CI)

The core file integrity monitoring functionality is complete.

Future versions may improve baseline management and monitoring capabilities.

---

## Disclaimer

This project was created for **educational purposes and defensive security learning**.

It is intended to demonstrate basic file integrity monitoring concepts using Python.