# 🏦 Real Banking System Using Python

A console-based **Real Banking System** developed using **Python and Object-Oriented Programming (OOP)** concepts.

## Features

- Account number and PIN login
- Deposit and withdrawal
- Fast Cash
- Cardless Deposit
- Fund Transfer
- Balance Enquiry
- Mini Statement
- Change PIN
- Transaction ID and timestamp generation
- Admin panel
- Environment-based admin credentials

## Technologies

- Python
- OOP
- datetime
- random
- python-dotenv

## Project Structure

```text
Real-Banking-System/
├── main.py
├── bank.py
├── .env.example
├── .gitignore
└── requirements.txt
```

## Run in VS Code

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install dependency:

```bash
pip install -r requirements.txt
```

Create `.env` by copying `.env.example`:

```env
ADMIN_USERNAME=your_username
ADMIN_PASSWORD=your_password
```

Run:

```bash
python main.py
```

If needed on Windows:

```bash
py main.py
```

## Demo Customer Accounts

| Account | Name | PIN |
|---|---|---:|
| 1001 | Swetha  | 2455 |
| 1002 | Nagaraj | 2703 |
| 1003 | Sree    | 5227 |

These are demo credentials for this learning project.

## GitHub Security

The real `.env` file is ignored by `.gitignore` and should **never be committed**.

Only `.env.example` should be pushed to GitHub.

> This is an educational project, not a production banking system. Real applications should use secure authentication, password/PIN hashing, databases, encryption, and proper authorization.

## Future Enhancements

- MySQL/SQLite database
- Secure PIN/password hashing
- Persistent transaction history
- Account creation
- OTP authentication
- GUI with Tkinter
- PDF statements
- Improved security and validation

## Author

**Nagaraj M**


GitHub: https://github.com/M-Nagaraj02
