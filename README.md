# CertiVerify – Advanced Certificate Verification Portal

## Project Overview
CertiVerify is a web-based certificate management and verification system built using Python Flask, HTML, CSS, JavaScript and SQLite.

## Features
- Advanced admin dashboard
- Generate student certificates
- Automatic unique certificate ID
- Store certificate details in SQLite
- Search certificate records
- Verify certificates using certificate ID
- Download certificates as PDF
- Revoke certificates
- Delete certificate records
- Dashboard statistics

## Technologies Used
- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript
- QR Code library
- ReportLab PDF library

## Installation

1. Install Python.
2. Open the project folder in VS Code.
3. Open the VS Code terminal.
4. Create a virtual environment:

```bash
py -m venv .venv
```

5. Install required packages:

```bash
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

6. Run the application:

```bash
.\.venv\Scripts\python.exe app.py
```

7. Open this address in your browser:

http://127.0.0.1:5000

## Database
The SQLite database is created automatically when the application starts.

## Project Purpose
This project demonstrates digital certificate generation, record management and certificate verification for educational purposes.