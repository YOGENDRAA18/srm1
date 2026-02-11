# PROTOTYPE HORIZON
# Safe Link Analyzer 

## Problem
Malicious links are a major cause of phishing, data theft, and malware attacks. Users often click links without knowing what lies behind them.

## Solution
TrueLink is a zero-touch URL analysis platform that previews links safely without user interaction. It captures screenshots, analyzes page behavior, and classifies link safety before users click.

## Key Features
- Paste-only URL analysis (no direct navigation)
- Automated screenshot preview
- Risk classification: SAFE / SUSPICIOUS / DANGEROUS / UNKNOWN
- Handles blocked and protected websites gracefully
- User-friendly interface for non-technical users

## How to Use
1. Open the deployed frontend link
2. Paste any URL into the input box
3. Click "Check Link"
4. View safety result and screenshot preview

## Tech Stack
- Frontend: HTML, CSS, JavaScript
- Backend: FastAPI (Python)
- Browser Automation: Playwright
- Image Handling: Pillow

## Limitations
Some high-security websites may block automated previews. In such cases, the system shows a secure fallback preview and warns the user.

## Hackathon
Built specifically for HackElite26 Prototype Round.

## Example links for testing 
##### https://example.com
##### https://httpbin.org
##### https://wikipedia.org
##### https://github.com
##### https://stackoverflow.com
##### http://neverssl.com
##### http://testphp.vulnweb.com
##### https://demo.testfire.net
##### http://zero.webappsecurity.com
##### http://info.cern.ch
##### http://testphp.vulnweb.com/login.php
##### https://demo.testfire.net/login.jsp
##### http://zero.webappsecurity.com/login.html
##### http://testhtml5.vulnweb.com

