# Website Status Checker

A small Python script that checks a list of websites and prints whether each is UP or DOWN, with status code and response time.

## Install
```bash
git clone https://github.com/<your-username>/site-checker.git
cd site-checker
pip install -r requirements.txt
```

## Run
```bash
python check.py            # table output
python check.py --json     # JSON output
```
Edit `sites.txt` (one URL per line) to change which sites are checked.

## Exit codes
- `0` – all sites up
- `1` – at least one site down

Check with `echo $?` (or `echo %errorlevel%` on Windows cmd).

## How it works
A site is DOWN if the status code is 400+ or the request fails/times out (5s).

## Screenshot
![output](screenshot.png)
