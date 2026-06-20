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
You can also just use your file manager to run it.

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

- Python
- Optional: Colorama for Windows terminal colors (Essentially not needed on most machines but you can use it anyways)

Install Colorama:

```bash
pip install colorama
```

## License

MIT
