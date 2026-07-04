import json
import os
from datetime import datetime

from playwright.sync_api import sync_playwright

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

LOG_FILE = os.path.join(
    BASE_DIR,
    "logs",
    "applications.json"
)


def save_application(data):

    try:
        with open(LOG_FILE, "r") as file:
            logs = json.load(file)

    except:
        logs = []

    logs.append(data)

    os.makedirs(
        os.path.dirname(LOG_FILE),
        exist_ok=True
    )

    with open(LOG_FILE, "w") as file:
        json.dump(logs, file, indent=4)


def auto_apply_job(job):

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False
        )

        page = browser.new_page()

        print("\nOpening Job Application Page...\n")

        try:

            page.goto(
                job["apply_link"],
                wait_until="domcontentloaded",
                timeout=30000
            )

        except Exception as e:

            print("\nPAGE LOAD FAILED\n")
            print(str(e))

            browser.close()

            return {
                "job_title": job["job_title"],
                "company": job["company"],
                "status": "Page Load Failed"
            }

        page.wait_for_timeout(5000)

        print("\nCURRENT URL AFTER CLICK:")
        print(page.url)

        try:

            response = page.goto(
                "https://remoteok.com/l/1128869",
                wait_until="domcontentloaded",
                timeout=30000
            )

            page.wait_for_timeout(5000)

            print("\nREDIRECTED URL:")
            print(page.url)

        except Exception as e:

            print("REDIRECT ERROR")
            print(str(e))

        print("\nPAGE TITLE:\n")
        print(page.title())

        print("\nCURRENT URL:\n")
        print(page.url)

        status = "Visited Apply Page"

        apply_selectors = [
            "text='Apply'",
            "text='Apply now'",
            "text='Apply Now'",
            "text='Apply for this job'",
            "text='Apply Here'",
            "text='Continue'",
            "text='Submit Application'"
        ]

        button_found = False

        for selector in apply_selectors:

            try:

                btn = page.locator(selector).first

                if btn.is_visible():

                    print(f"\nFOUND BUTTON: {selector}\n")

                    btn.click()

                    page.wait_for_timeout(5000)

                    print("\nAFTER CLICK URL:\n")
                    print(page.url)

                    status = "Apply Button Clicked"

                    button_found = True

                    break

            except Exception as e:

                print(f"\nFAILED SELECTOR: {selector}")
                print(str(e))

        if not button_found:

            print("\nNO APPLY BUTTON FOUND\n")

            status = "Apply Button Not Found"

        application_data = {
            "job_title": job["job_title"],
            "company": job["company"],
            "resume_used": job["best_resume"],
            "match_score": job["match_score"],
            "status": status,
            "final_url": page.url,
            "applied_at": str(datetime.now())
        }

        save_application(application_data)

        print("\nAPPLICATION LOG SAVED\n")

        print("\nALL BUTTONS FOUND:\n")

        try:

            for btn in page.locator("button").all():

                try:

                    text = btn.inner_text()

                    if text.strip():

                        print("BUTTON:", text)

                except:
                    pass

        except:
            pass

        print("\nALL APPLY LINKS FOUND:\n")

        try:

            for link in page.locator("a").all():

                try:

                    text = link.inner_text().strip()

                    href = link.get_attribute("href")

                    if text and "apply" in text.lower():

                        print("\n------------------")
                        print("TEXT:", text)
                        print("URL:", href)
                        print("------------------")

                except:
                    pass

        except:
            pass

        browser.close()

        return application_data