"""Use a fresh Compose demo only. This test edits product 1001."""
import os
from playwright.sync_api import sync_playwright, expect


def edit(page, value, status):
    price = page.locator('[row-id="1001"] [col-id="min_price"]')
    price.dblclick()
    editor = price.locator("input")
    editor.fill(str(value))
    with page.expect_response(lambda r: r.request.method == "PATCH") as result:
        editor.press("Enter")
    assert result.value.status == status
    print("PATCH", value, status)


def check(page):
    page.goto(os.getenv("DEMO_URL", "http://127.0.0.1:8000"))
    price = page.locator('[row-id="1001"] [col-id="min_price"]')
    expect(price).to_have_text("2,450,000")
    edit(page, 2500000, 200)
    expect(price).to_have_text("2,500,000")
    page.reload()
    expect(price).to_have_text("2,500,000")
    edit(page, 3000000, 422)
    expect(page.get_by_text("Invalid price range.", exact=False)).to_be_visible()
    expect(price).to_have_text("2,500,000")
    page.reload()
    expect(price).to_have_text("2,500,000")
    edit(page, 2450000, 200)
    expect(price).to_have_text("2,450,000")
    page.get_by_role("searchbox").fill("CAM-202")
    expect(page.get_by_text("Vista instant camera")).to_be_visible()
    expect(price).to_have_count(0)
    page.get_by_role("button", name="فارسی").click()
    expect(page.get_by_text("هدفون بی‌سیم اکو")).to_be_visible()
    expect(page.locator('[dir="rtl"] main')).to_be_visible()
    print("Verified persistence, rejected edits, search and RTL")


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=os.getenv("BROWSER_CHANNEL"))
        check(browser.new_page(viewport={"width": 1280, "height": 800}))
        browser.close()
