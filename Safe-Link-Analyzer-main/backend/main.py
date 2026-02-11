from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from playwright.sync_api import sync_playwright
import base64

app = FastAPI()

# Allow frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class LinkRequest(BaseModel):
    url: str

@app.post("/analyze")
def analyze_link(data: LinkRequest):
    url = data.url.strip()

    if not url.startswith("http"):
        return {
            "risk": "INVALID",
            "reason": "Input is not a valid URL",
            "screenshot": None
        }

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, timeout=15000)

            screenshot = page.screenshot()
            html = page.content().lower()
            browser.close()

        # Risk detection
        if "password" in html or "login" in html:
            risk = "DANGEROUS"
            reason = "Page requests login credentials"
        elif "email" in html:
            risk = "SUSPICIOUS"
            reason = "Page asks for personal information"
        else:
            risk = "SAFE"
            reason = "No immediate threat indicators"

        return {
            "risk": risk,
            "reason": reason,
            "screenshot": base64.b64encode(screenshot).decode()
        }

    except Exception:
        # Blocked / protected websites
        return {
            "risk": "UNKNOWN",
            "reason": "Website blocks automated preview or uses anti-bot protection",
            "screenshot": None
        }


    # Risk logic (simple but effective)
    risk = "SAFE"
    reason = "No obvious threat detected"

    if "password" in html or "login" in html:
        risk = "DANGEROUS"
        reason = "Page asks for login credentials"
    elif "email" in html:
        risk = "SUSPICIOUS"
        reason = "Page requests personal information"

    screenshot_base64 = base64.b64encode(screenshot_bytes).decode()

    return {
        "risk": risk,
        "reason": reason,
        "screenshot": screenshot_base64
    }
