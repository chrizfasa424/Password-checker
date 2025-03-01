# Password Strength Analyzer: A Comprehensive Tool for Secure Passwords 🔐

![Password Strength Analyzer](https://img.shields.io/badge/Download-Release-brightgreen) [![GitHub Releases](https://img.shields.io/github/release/ananghebat/Password-Strength-Analyzer.svg)](https://github.com/ananghebat/Password-Strength-Analyzer/releases)

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

## Overview

Password Strength Analyzer is a GUI-based Python application designed to evaluate password strength. This tool uses entropy calculation, checks against common wordlists, and validates passwords against real-world data breaches using the Have I Been Pwned API. 

## Features

- **Entropy Calculation**: Measures the randomness of your password.
- **Common Wordlist Check**: Evaluates passwords against a list of common passwords.
- **Breach Check**: Uses the Have I Been Pwned API to check if your password has appeared in known data breaches.
- **User-Friendly Interface**: Built with Tkinter for a smooth user experience.
- **Regex Validation**: Validates password complexity based on customizable rules.
- **SHA1 Hashing**: Securely hashes passwords for checks against the breach database.

## Installation

To get started, download the latest release from the [Releases section](https://github.com/ananghebat/Password-Strength-Analyzer/releases). You need to download the file and execute it on your machine.

### Requirements

- Python 3.x
- Tkinter (usually included with Python)
- Requests library (install via pip)

```bash
pip install requests
```

## Usage

1. Launch the application.
2. Enter your password in the input field.
3. Click on the "Check Password" button.
4. Review the results, including entropy score, breach status, and common wordlist checks.

## How It Works

### Entropy Calculation

Entropy measures the unpredictability of your password. The higher the entropy, the stronger the password. The formula used is:

\[ \text{Entropy} = \log_2(N^L) \]

Where:
- \( N \) is the number of possible symbols.
- \( L \) is the length of the password.

### Common Wordlist Check

The application compares the entered password against a list of common passwords. This list includes easily guessable passwords like "123456" and "password".

### Breach Check

Using the Have I Been Pwned API, the application checks if your password has been part of any known data breaches. This is done by hashing your password using SHA1 and querying the API.

### Regex Validation

You can customize the password complexity rules using regular expressions. This allows you to enforce specific requirements, such as including numbers, special characters, or uppercase letters.

## Contributing

Contributions are welcome! If you would like to contribute to the project, please follow these steps:

1. Fork the repository.
2. Create a new branch (`git checkout -b feature/YourFeature`).
3. Make your changes.
4. Commit your changes (`git commit -m 'Add some feature'`).
5. Push to the branch (`git push origin feature/YourFeature`).
6. Open a Pull Request.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Contact

For any inquiries or feedback, please reach out via GitHub or email.

Explore the [Releases section](https://github.com/ananghebat/Password-Strength-Analyzer/releases) for the latest updates and versions.