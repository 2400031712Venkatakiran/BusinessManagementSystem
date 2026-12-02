# Account Management Exercise

A Python command-line exercise that models bank accounts and basic account operations with object-oriented programming.

## Features

- Create account records.
- Deposit and withdraw funds.
- Search accounts by account number.
- Display stored accounts.
- Identify the account with the largest balance.
- Mark an account as closed.

## Technologies

- Python 3
- Classes and encapsulation
- In-memory lists

## Project structure

```text
.
├── Business.py
└── README.md
```

## Run

```bash
python Business.py
```

Use the numbered menu to interact with the account manager.

## Current limitations

This is a learning exercise, not a real banking system. It has no persistent storage, authentication, transaction audit trail, or production-grade validation. Deposit and withdrawal inputs also need stronger validation.

## Possible improvements

- Reject non-positive transaction amounts.
- Prevent operations on inactive accounts.
- Handle an empty account collection when selecting the largest balance.
- Add unit tests and persistent storage.

## Learning outcomes

Encapsulation, object composition, searching collections, and implementing business operations.