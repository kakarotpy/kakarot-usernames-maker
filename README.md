<div align="center">

# KAKAROT USERNAMES MAKER

### A Lightweight, Secure & Customizable Username Generator

Generate unique usernames with customizable length ranges, cryptographically strong randomness, and automatic TXT export.

<br>

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-Apache--2.0-blue?style=for-the-badge)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Cross--Platform-green?style=for-the-badge)](#compatibility)
[![Dependencies](https://img.shields.io/badge/Dependencies-None-success?style=for-the-badge)](#requirements)

[GitHub Repository](https://github.com/kakarotpy/kakarot-usernames-maker)

</div>

---

## Overview

**KAKAROT USERNAMES MAKER v1.0** is a Python command-line application for generating unique usernames in a configurable character-length range.

Choose the minimum and maximum length, specify how many usernames to generate, and save the results to a TXT file.

The generator calculates the available combinations before starting. It also selects unused combinations directly instead of repeatedly generating random strings and retrying collisions. This prevents the application from getting stuck when the requested quantity approaches the available capacity.

## Features

- **Custom length range:** Choose a minimum and maximum length from 3 to 20 characters.
- **Configurable quantity:** Choose how many usernames to generate.
- **Capacity validation:** Calculates the exact number of possible usernames before generation.
- **Guaranteed uniqueness:** Does not generate duplicate usernames within a run.
- **Secure randomness:** Uses Python's built-in `secrets` module.
- **Consistent format:** Lowercase English letters and digits, with a letter as the first character.
- **TXT export:** Saves one username per line.
- **Custom output filename:** Choose the name of the output file.
- **Colored CLI:** Displays a formatted terminal interface.
- **Generation summary:** Shows the generated count, length range, uniqueness, elapsed time, and output path.
- **No third-party dependencies:** Uses only the Python standard library.

## Requirements

- Python 3.8 or newer.
- No external packages.

## Installation

Clone the repository:

```bash
git clone https://github.com/kakarotpy/kakarot-usernames-maker.git
```

Navigate to the project directory:

```bash
cd kakarot-usernames-maker
```

Run the application:

```bash
python main.py
```

On systems where Python 3 is invoked with `python3`:

```bash
python3 main.py
```

## Usage

Start the application:

```bash
python main.py
```

The CLI will ask for three settings.

### 1. Username length range

Enter two numbers separated by a space: the minimum length followed by the maximum length.

```text
[?] Username length range (e.g. 3 7): 3 7
```

Each generated username will have a length between 3 and 7 characters, inclusive.

| Input | Result |
|---|---|
| `3 3` | Exactly 3 characters |
| `3 7` | Between 3 and 7 characters |
| `5 10` | Between 5 and 10 characters |
| `8 15` | Between 8 and 15 characters |

The supported range is 3–20 characters.

### 2. Number of usernames

Enter the number of unique usernames to generate.

```text
[?] Number of usernames: 10000
```

The application calculates the available capacity for the selected length range and rejects quantities that exceed it. The maximum generation request is 10,000,000 usernames.

### 3. Output filename

Enter a filename for the TXT output:

```text
[?] Output filename [usernames.txt]: my_usernames
```

The `.txt` extension is added automatically when it is missing. Press Enter to use `usernames.txt`.

## Username Format

Generated usernames follow these rules:

| Property | Format |
|---|---|
| First character | Lowercase English letter (`a-z`) |
| Remaining characters | Lowercase letters (`a-z`) and digits (`0-9`) |
| Minimum length | 3 characters |
| Maximum length | 20 characters |
| Special characters | Not used |
| Duplicates | Not generated within the same run |

This conservative character set is intended to improve compatibility with username fields across services. Every platform has its own validation rules, so acceptance cannot be guaranteed.

## Capacity Validation

The generator calculates the exact number of possible usernames for the selected length range.

For a fixed length `L`, the number of possible usernames is:

```text
26 × 36^(L - 1)
```

The first character has 26 possible lowercase letters. Every remaining character has 36 possible values: 26 letters and 10 digits.

For a range of lengths, the capacities for each allowed length are added together.

For example, selecting `3 3` allows:

```text
26 × 36² = 33,696 unique usernames
```

A request above the available capacity is rejected before generation. The generator selects unused combinations directly, so it does not depend on an endless retry loop when the available username space becomes full.

## Output

Generated usernames are saved in a plain-text file, one username per line.

Example:

```text
k4a
m82x
a9k2p
z7m4q1
b8x2k9a
```

After saving, the CLI displays a summary similar to:

```text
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
```

The values above are illustrative; actual usernames and execution time will vary.

## Compatibility

| Platform | Support |
|---|---|
| Windows | Supported |
| Linux | Supported |
| macOS | Supported |
| Android (Termux) | Supported |

## Project Structure

```text
kakarot-usernames-maker/
├── main.py
├── README.md
└── LICENSE
```

The TXT output file is created when the application runs and is not required for installation.

## Limitations

- Username length must be between 3 and 20 characters.
- The application generates usernames but does not check whether they are available on external platforms.
- Uniqueness is guaranteed within one generation run.
- The maximum generation request is 10,000,000 usernames.
- Large generation requests can require substantial memory and disk space.

## License

This project is licensed under the **Apache License, Version 2.0**.

You may use, modify, distribute, and sublicense this software under the terms of the license.

See the [LICENSE](LICENSE) file for the complete license text.

**SPDX-License-Identifier:** `Apache-2.0`

Copyright © 2026 KAKAROT

## Author

<div align="center">

### KAKAROT

[![GitHub](https://img.shields.io/badge/GitHub-kakarotpy-181717?style=for-the-badge&logo=github)](https://github.com/kakarotpy)

[github.com/kakarotpy/kakarot-usernames-maker](https://github.com/kakarotpy/kakarot-usernames-maker)

</div>

---

<div align="center">

**KAKAROT USERNAMES MAKER**

*Simple. Fast. Random. Unique.*

</div>
