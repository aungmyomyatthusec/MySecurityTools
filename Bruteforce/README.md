# HTTP GET Login Brute-Force Lab Script

A basic Python script for testing HTTP GET login endpoints with a wordlist when no brute-force controls (such as rate limiting, lockouts, or CAPTCHAs) are enabled.

## Setup

- Python 3.x
- requests library
`bash
pip install requests
Usage
1. ​Edit file in BruteforceTool-get-0.1.py to point to your wordlist path.
2. ​Edit url in BruteforceTool-get-0.1.py to set your target login URL and query parameters.
3. ​Run 
    py BruteforceTool-get-0.1.py
​4. Monitor the single-line progress output; the script prints the first match without "Fail Login" and stops.
5  ​If no matching password is found in the wordlist, it displays 'Done.No match password'
