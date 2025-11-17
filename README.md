# PDF Converter 🖼️➡️📄

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/) 
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE) 
[![PyPI](https://img.shields.io/badge/Pillow-required-orange)](https://pypi.org/project/Pillow/)

A simple Python script to convert images into PDF.  
Supported formats: `.png`, `.jpg`, `.jpeg`, `.webp`, `.bmp`.

---
![PDF_Converter](images/pdf_converter_example.png)

## 🚀 Requirements

- Python 3.x
- Python library: [Pillow](https://pypi.org/project/Pillow/)

---

## ⚡ Installation

1. Clone the repository or download the project.
2. Open a terminal in the project folder.
3. Create a virtual environment:

```bash
python -m venv venv
```
Activate the virtual environment:
- Windows CMD: venv\Scripts\activate
- Windows PowerShell: venv\Scripts\Activate.ps1
- macOS/Linux: source venv/bin/activate

Install the required libraries:
```bash
pip install -r requirements.txt
```

---

## 🖌️ Usage

1. Put the images you want to convert in the images_to_convert folder.

2. Run the script:

```bash
python PDF_Converter.py
```

3. Follow the on-screen instructions to select the image.

4. The generated PDF will be saved in the same folder as the original image.

- Tip: type quit at any time to exit.

---

## 💻 Standalone version (Windows)

For users without Python, a ready-to-use **.exe** is available in the **Releases section**.

Put your images in the images_to_convert folder in the same path and run the executable directly.

---

## 📝 Notes

The images_to_convert folder is automatically created if it does not exist.

If the folder is empty, the program will guide the user to add images without closing immediately.

---

## 📄 License

This project is released under the MIT License.

