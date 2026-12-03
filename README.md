<div align="center">KAKAROT USERNAMES MAKER

A Lightweight, Secure & Customizable Username Generator

Generate unique usernames with customizable length ranges, cryptographically strong randomness, and automatic TXT export.

<br>""Python" (https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)" (https://www.python.org/)
""License" (https://img.shields.io/badge/License-Apache--2.0-blue?style=for-the-badge)" (LICENSE)
""Platform" (https://img.shields.io/badge/Platform-Cross--Platform-green?style=for-the-badge)" (#compatibility)
""Dependencies" (https://img.shields.io/badge/Dependencies-None-success?style=for-the-badge)" (#requirements)

"GitHub Repository" (https://github.com/kakarotpy/kakarot-usernames-maker)

</div>---

Overview

KAKAROT USERNAMES MAKER is a Python-based command-line utility designed to generate unique, randomly constructed usernames.

With customizable length ranges, configurable generation quantities, and automatic file export, it provides a simple and efficient way to generate username collections.

Features

- Custom Length Range: Define minimum and maximum username lengths.
- Flexible Generation: Generate your desired number of usernames.
- Duplicate Prevention: Prevent duplicate usernames within each generation.
- Secure Randomization: Uses Python's built-in "secrets" module.
- Universal Character Set: Lowercase English letters and numeric characters.
- Letter Prefix: Every username starts with a letter.
- TXT Export: Automatically saves generated usernames to a text file.
- Custom Output Filename: Choose your preferred output filename.
- Colored CLI: Clean and readable terminal interface.
- Generation Statistics: Displays generation count, length range, execution time, and output location.
- Cross-Platform: Compatible with Windows, Linux, macOS, and Android Termux.
- Zero Dependencies: No external Python packages required.

Requirements

- Python 3.8 or newer.
- No third-party dependencies.

Installation

1. Clone the Repository

git clone https://github.com/kakarotpy/kakarot-usernames-maker.git

2. Navigate to the Project Directory

cd kakarot-usernames-maker

3. Run the Application

python main.py

For Linux:

python3 main.py

Usage

Launch the generator:

python main.py

The application will interactively request your generation settings.

1. Username Length Range

Choose the minimum and maximum username lengths.

Example:

[?] Username length range (e.g. 3 7): 3 7

This generates usernames with randomly selected lengths between 3 and 7 characters.

Input| Result
"3 3"| Exactly 3 characters
"3 7"| Between 3 and 7 characters
"5 10"| Between 5 and 10 characters
"8 15"| Between 8 and 15 characters

2. Number of Usernames

Specify how many usernames you want to generate.

Example:

[?] Number of usernames: 10000

3. Output Filename

Choose your preferred output filename.

Example:

[?] Output filename [usernames.txt]: my_usernames

The ".txt" extension is added automatically when necessary.

Press Enter to use the default filename.

Output Preview

After generation, the application displays a summary containing generation statistics.

Example:

========== GENERATION COMPLETE ==========

[+] Generated  : 10000
[+] Length     : 3-7
[+] Unique     : 100%
[+] Time       : 0.2451s
[+] Saved to   : /path/to/my_usernames.txt

========== PREVIEW ==========

  + k4a
  + m82x
  + a9k2p
  + z7m4q1
  + b8x2k9a
  ... and 9995 more

========================================

All generated usernames are saved in a standard TXT file, with one username per line.

Username Format

Generated usernames follow a restricted character format designed to maximize compatibility.

Property| Format
First character| Lowercase letter ("a-z")
Remaining characters| Lowercase letters and digits
Minimum length| 3
Maximum length| 20
Special characters| Not included
Duplicate usernames| Prevented

Note: Username restrictions vary between platforms. This format does not guarantee acceptance on every service. The generator does not check username availability.

Project Structure

kakarot-usernames-maker/
│
├── main.py
├── README.md
├── LICENSE
└── usernames.txt

"usernames.txt" is generated automatically when the application runs using the default output filename.

Compatibility

Operating System| Support
Windows| Supported
Linux| Supported
macOS| Supported
Android (Termux)| Supported

Security & Randomness

KAKAROT USERNAMES MAKER uses Python's built-in "secrets" module for random character selection.

Unlike ordinary pseudo-random generation, "secrets" is designed to provide cryptographically strong randomness.

Duplicate prevention is implemented using Python sets.

Limitations

- Minimum username length: 3 characters.
- Maximum username length: 20 characters.
- Username availability is not verified.
- Uniqueness is guaranteed within each generation.
- Large generation requests may require additional memory.

License

This project is licensed under the Apache License, Version 2.0.

You are free to use, modify, distribute, and sublicense this software under the terms and conditions of the license.

See the "LICENSE" (LICENSE) file for the complete license text.

SPDX-License-Identifier: "Apache-2.0"

Copyright © 2026 KAKAROT

Author

<div align="center">KAKAROT

""GitHub" (https://img.shields.io/badge/GitHub-kakarotpy-181717?style=for-the-badge&logo=github)" (https://github.com/kakarotpy)

Project: KAKAROT USERNAMES MAKER

Repository: "github.com/kakarotpy/kakarot-usernames-maker" (https://github.com/kakarotpy/kakarot-usernames-maker)

</div>---

<div align="center">KAKAROT USERNAMES MAKER

Simple. Fast. Random. Unique.

</div>
