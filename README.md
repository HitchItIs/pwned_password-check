# Password Leak Checker

A Python command line tool that checks whether a password appears in the Have I Been Pwned Pwned Passwords dataset.

I built this project to learn more about API requests, privacy, asynchronous processing, and handling user input.

## How the check works

The program calculates a SHA1 hash on the local machine. It sends only the first five characters of that hash to the Pwned Passwords range API. The service returns matching hash endings for that prefix, and the program checks the remaining characters locally.

The password itself and the complete hash are not sent to the service.

SHA1 is used because it is part of the range API protocol. It should not be used as a password storage method. A result of `SAFE` only means that no match was returned by the queried dataset. It does not prove that a password is strong or impossible to guess.

## Features

The tool has an interactive mode for checking one password and a batch mode for checking a text file. Batch processing reads the file as it goes and keeps the number of active tasks under a configured limit. Requests are also limited, and selected temporary server errors are retried.

The program overwrites its mutable input buffer after processing. This is a best effort cleanup only. Python and its libraries can create other copies of a value, so this cannot guarantee that all traces are removed from memory.

## Install

You need Python 3.9 or newer.

Create a virtual environment and install the requirements:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On Linux or macOS:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Use it

Start interactive mode:

```bash
python pwned_checker.py
```

To check a text file with one password on each line:

```bash
python pwned_checker.py ./passwords.txt
```

The program prints one of three results. `PWNED` means the dataset contains a match. `SAFE` means no match was found. `ERROR` means the request did not return usable data.

Only use password data that you are allowed to handle. Keep input files private and never commit them to this repository.

## Run the tests

```bash
python -m unittest discover -v
```

## Project files

`pwned_checker.py` starts the program.

`security.py` contains the hashing and buffer cleanup functions.

`api_client.py` handles requests, rate limits, and retries.

`processor.py` reads input files and manages batch processing.

`test_security.py` contains tests for the security helper functions.

## Limitations

This is a learning project, not a production password audit tool. It depends on the HIBP service and the data available from that service. It does not check password strength, password reuse on private systems, or whether an account has been accessed by someone else.
