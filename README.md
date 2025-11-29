# syspeek

`syspeek` is a small Python utility for inspecting basic system information (CPU, memory, processes, etc.). It is intended to be run from the command line and can be easily extended.

## Prerequisites

- Python 3.10+ installed
- `pip` available on your PATH

## Installation

From the project directory:

```bash
python -m pip install -r requirements.txt
```

If there is no `requirements.txt`, you can install dependencies manually, for example:

```bash
python -m pip install psutil
```

## Usage

Run the main script from the project root:

```bash
python syspeek.py
```

Refer to the in‑code documentation or run with `-h`/`--help` (if supported) for available options.

## Development

- Edit `syspeek.py` to change or extend functionality.
- Use a virtual environment when installing dependencies:
  ```bash
  python -m venv .venv
  source .venv/bin/activate  # On Windows PowerShell: .venv\\Scripts\\Activate.ps1
  ```

## License

Add your preferred license here (e.g., MIT, Apache-2.0).
