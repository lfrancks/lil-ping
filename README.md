# lil-ping

A tiny Python script that checks if a host is reachable using `ping`.

## Features

- Simple and lightweight
- Colored success/failure output
- Works on Windows, Linux, and macOS

## Usage

Run the script:

```bash
python lil-ping.py
```

Change the target host inside the script:

```python
target = "google.com"
```

## Example Output

```text
Success! The host is online.
```

or

```text
Failed. Could not reach the host.
```

## Requirements

- Python 3
- Optional: Colorama for Windows terminal colors

Install Colorama:

```bash
pip install colorama
```

## License

MIT
