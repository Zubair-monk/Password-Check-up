# Password Security Check-Up

A python-based validation tool designed to check whether a password meets  a set of predefined security policies.

## features

The program checks passwords against the following requirements:

- Minimum of 8 characters
- At least one numerical character
- At least one alphabetic character
- At least one special character
- At least one uppercase letter
- At least one lowercase letter
- Prevents the use of common names
- Re-prompts the user if the password fails a requirement

## How It Works

The user enters a password which is then checked against each security
requirement.

If a requirement is not satisfied, the program explains what is missing
and asks the user to enter another password.

If all requirements are satisfied, the password is accepted.

## How to Run

Make sure Python 3 is installed.

Run the following command from the project directory:

```bash
python "Password-check up.py"
