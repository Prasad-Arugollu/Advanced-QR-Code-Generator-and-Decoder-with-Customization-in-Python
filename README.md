# Advanced-QR-Code-Generator-and-Decoder-with-Customization-in-Python

<!-- Badges -->

[![License: Unlicense](https://img.shields.io/badge/license-Unlicense-blue.svg)](http://unlicense.org/)
[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)]()


## Description

This Python script provides an advanced QR code generator and decoder with customization options. You can create QR codes from text data, customize the fill and background colors, adjust the size, and even embed a logo in the center of the QR code. Additionally, the script can decode QR codes from image files.

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [How to Use](#how-to-use)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)
- [Footer](#footer)

## Features

- 🎨 **Customizable QR Code Generation:** Create QR codes with custom data, filename, fill color, and background color.
- 🖼️ **Logo Embedding:** Option to embed a logo in the center of the QR code.
- 🔍 **QR Code Decoding:** Decode QR codes from an image file.
- 💻 **User-Friendly Interface:** Command-line interface for generating QR codes.

## Tech Stack

- Python
- Libraries:
    - qrcode
    - pyzbar
    - Pillow (PIL)

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/Prasad-Arugollu/Advanced-QR-Code-Generator-and-Decoder-with-Customization-in-Python.git
    cd Advanced-QR-Code-Generator-and-Decoder-with-Customization-in-Python
    ```
2.  Install the required packages using pip:
    ```bash
    pip install qrcode Pillow pyzbar
    ```

## Usage

1.  Run the script:
    ```bash
    python qr_code.py
    ```
2.  The script will prompt you to enter the following information:
    -   Text/data for the QR code
    -   Filename to save the QR code (default: `qr.png`)
    -   QR color (default: `black`)
    -   Background color (default: `white`)
    -   Box size (default: `10`)
    -   Logo image path to embed (optional)

## How to Use

This tool can be used to generate and decode QR codes for various purposes, such as:

-   Sharing website URLs
-   Encoding contact information
-   Creating QR codes for promotional materials
-   Decoding QR codes from images

Example:

1. Run the script:
   ```bash
   python qr_code.py
   ```
2. Enter the requested information:
   ```
   Enter text/data for QR code: https://www.example.com
   Enter filename to save QR (default: qr.png): example.png
   Enter QR color (default: blue): blue
   Enter background color (default: white): white
   Enter box size (default: 10): 12
   Enter logo image path to embed (optional): logo.png
   ```
3. The QR code will be generated and saved as `example.png`, and the decoded data will be printed to the console.

## Project Structure

```
Advanced-QR-Code-Generator-and-Decoder-with-Customization-in-Python/
├── qr_code.py          # Main script for QR code generation and decoding
└── README.md           # Project documentation
```

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues to suggest improvements or report bugs.

## License

This project is licensed under the Unlicense - see the [LICENSE](https://unlicense.org/) file for details.

## Footer

**Advanced-QR-Code-Generator-and-Decoder-with-Customization-in-Python**

- Repository: [https://github.com/Prasad-Arugollu/Advanced-QR-Code-Generator-and-Decoder-with-Customization-in-Python](https://github.com/Prasad-Arugollu/Advanced-QR-Code-Generator-and-Decoder-with-Customization-in-Python)
- Author: Prasad-Arugollu

⭐️ Like this project? Give it a star on [GitHub](https://github.com/Prasad-Arugollu/Advanced-QR-Code-Generator-and-Decoder-with-Customization-in-Python)!

Fork it and contribute!
