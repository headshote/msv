# Mass Site Visitor

Mass Site Visitor is a cross-platform Python/Tkinter desktop application for browser automation, controlled page visits, proxy testing, and proxy discovery. It uses Selenium 4 and Selenium Manager so the browser and matching driver can be resolved by the installed browser.

## Requirements

- Python 3.12 or newer
- Chrome or Firefox
- Tkinter available for your Python installation

## Development setup

```bash
python -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"
./.venv/bin/python -m pytest
```

On Windows, activate the virtual environment with `.venv\Scripts\activate` and run `python -m pytest`.

Start the application with:

```bash
python siteVisitor.py
```

## Configuration

Application data is stored in `~/Mass Site Visitor` on Linux/macOS and the equivalent user profile location on Windows. Settings are saved in JSON format at `userconfig/config.json`. Legacy XML and line-based settings are still read as migration fallbacks.

## Building

```bash
python -m pip install -e ".[build]"
pyinstaller --clean --noconfirm --onefile --windowed --name "Mass Site Visitor" siteVisitor.py
```

Tkinter applications require a local display. Selenium Manager requires network access the first time it resolves a browser driver.

## Legacy notice

The original project was maintained until 2023 and used bundled Selenium 3, PhantomJS, and Windows-only executables. The 2.5 modernization removes PhantomJS and fixed driver binaries, adds Python 3.12 packaging metadata, migrates settings to JSON, and updates Selenium usage to modern APIs.
