from playwright.sync_api import sync_playwright

def scrape_remoteok_jobs():

    jobs = []

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)

        page = browser.new_page()

        page.goto("https://remoteok.com/remote-dev-jobs")

        page.wait_for_timeout(5000)

        job_cards = page.query_selector_all("tr.job")

        for job in job_cards[:10]:

            try:

                title_element = job.query_selector("h2")
                company_element = job.query_selector("h3")

                title = title_element.inner_text()
                company = company_element.inner_text()

                link = job.get_attribute("data-href")

                jobs.append({
                    "title": title,
                    "company": company,
                    "apply_link": f"https://remoteok.com{link}"
                })

            except:
                continue

        browser.close()

    return jobs