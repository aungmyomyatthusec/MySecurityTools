# HTTP POST Login Brute-Force Script

A basic Python script for testing HTTP POST login endpoints with a wordlist when no brute-force controls (such as rate limiting, lockouts, or CAPTCHAs) are enabled.

## Setup

- Python 3.x
- requests library

`bash
pip install requests
Usage
​1 Edit file in BruteforceTool-post-0.1.py to point to your wordlist path.
2 ​Edit url in BruteforceTool-post-0.1.py to set your target login URL, and update data (username, password, submit) if your form uses different field names.
3 Run
    py BruteforceTool-post-0.1.py
4 Monitor the single-line progress output; the script prints the first match without "Fail Login" and stops.
​5 If no matching password is found in the wordlist, it displays Done.No match password.