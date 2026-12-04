# TWRP CLI Desktop

Independent Android diagnostic CLI for desktop computers.

## Supported platforms

- Windows
- Linux
- macOS

## Features

- System information
- USB device scanning
- ADB device recognition
- Android manufacturer and model detection
- Fastboot device detection
- Basic device diagnostics

## Requirements

- Python 3
- Android Platform Tools (ADB and Fastboot)
- USB permissions and drivers where required

## Installation

### Windows

```powershell
.\install\windows.ps1
py twrp.py
```

### Linux

```bash
bash install/linux.sh
python3 twrp.py
```

### macOS

```bash
bash install/macos.sh
python3 twrp.py
```

## Important

This is an independent diagnostic CLI project. It is not the official
Team Win Recovery Project recovery.

USB identification depends on operating-system permissions and available
drivers. ADB information requires USB debugging authorization.

## Android / Termux

Install Git and clone the project:

```bash
pkg update -y
pkg install git -y
git clone https://github.com/PedroCaioTWRP/TWRP-CLI-Desktop.git
cd TWRP-CLI-Desktop
bash installers/termux.sh
