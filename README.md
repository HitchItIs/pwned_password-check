# Password Leak Checker

A Python command-line tool that checks whether a password appears in the Have I Been Pwned (HIBP) Pwned Passwords dataset.

The project focuses on understanding the range-query approach, API integration, bounded asynchronous batch processing, and careful handling of password input.

## Privacy model

The checker uses the Pwned Passwords range API:

1. The SHA-1 digest is calculated locally.
2. Only the first five hexadecimal characters (the prefix) are sent to the HIBP range endpoint.
3. The API returns matching hash suffixes for that prefix.
4. The remaining hash suffix is compared locally.

Plaintext passwords and complete SHA-1 hashes are not sent to the API.

**Important:** SHA-1 is used here because it is part of the HIBP range protocol. It is not a recommendation to use SHA-1 for password storage. A result of `SAFE` only means that the queried dataset returned no matching hash at the time of the request; it does not prove that a password is strong or impossible to guess.

## Features

- Interactive password checks using hidden terminal input.
- Batch processing of a UTF-8 text file containing one password per line.
- Asynchronous file reading with `aiofiles`.
- Bounded in-flight tasks to avoid creating an unbounded number of requests.
- Request concurrency control and token-bucket rate limiting.
- Retry handling for HTTP rate-limit and selected server-error responses.
- Unit tests for hashing and mutable-buffer clearing.

The application overwrites its mutable `bytearray` input buffers after processing. This is best-effort cleanup only: Python strings are immutable, and the interpreter or libraries may create copies that cannot be reliably erased. Do not treat this as guaranteed secure memory erasure.

## Requirements

- Python 3.9 or newer
- Dependencies listed in `requirements.txt`

## Installation

```bash
python -m venv .venv
```

Activate the environment, then install the dependencies:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Linux / macOS**
```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Usage

### Interactive mode

```bash
python pwned_checker.py
```

Enter a password when prompted. Type `exit` to leave the application.

### Batch mode

Create a UTF-8 text file with one password per line, then run:

```bash
python pwned_checker.py ./passwords.txt
```

The program prints one result per input line:

- `PWNED`: the queried dataset reports one or more matches.
- `SAFE`: no matching suffix was returned.
- `ERROR`: the API request did not return usable data.

Only process password data that you are authorised to handle. Keep input files local and do not commit them to the repository.

## Project structure

| File | Responsibility |
| --- | --- |
| `pwned_checker.py` | CLI entry point and interactive flow |
| `security.py` | Local SHA-1 hashing, hash splitting, mutable-buffer cleanup |
| `api_client.py` | HIBP range requests, rate limiting, retry handling |
| `processor.py` | Streaming file input and bounded asynchronous batch processing |
| `test_security.py` | Unit tests for security helpers |

## Tests

Run the test suite with:

```bash
python -m unittest discover -v
```

## Scope and limitations

This is a learning project, not a production password-management or security-audit product. It depends on the availability and current contents of the HIBP service, and it does not assess password strength, reuse across private systems, or whether an account itself has been compromised.
