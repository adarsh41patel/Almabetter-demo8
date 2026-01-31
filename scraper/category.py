def get_products(page):
    page.goto(page.url)
    for _ in range(10):
        page.mouse.wheel(0, 3000)
        page.wait_for_timeout(800)

    cards = page.locator("a[href*='product']")
    links = list(set(cards.evaluate_all(
        "els => els.map(e => e.href)"
    )))
    return links
