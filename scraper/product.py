def extract_product(page, url):
    page.goto(url)
    page.wait_for_timeout(2000)

    name = page.locator("h1").inner_text()

    price = page.locator("[data-qa='price']").inner_text()

    breadcrumb = page.locator("nav").inner_text().lower()
    if "walking" in breadcrumb:
        subcategory = "Walking"
    elif "running" in breadcrumb:
        subcategory = "Running"
    elif "casual" in breadcrumb:
        subcategory = "Casual"
    else:
        subcategory = "Shoes"

    colors = page.locator("button[aria-label]")
    color_count = max(colors.count(), 1)

    data = []
    for i in range(color_count):
        if colors.count() > 0:
            colors.nth(i).click()
            page.wait_for_timeout(800)
            variant = colors.nth(i).get_attribute("aria-label")
        else:
            variant = "Default"

        image = page.locator("img").first.get_attribute("src")

        data.append((name, subcategory, variant, price, image))

    return data
