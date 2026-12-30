# test_UI_olga_tsylko

Automated UI tests for the demo online store `http://testshop.qa-practice.com` built with **Python 3.10**,
**Playwright**, **pytest** and **Allure** using the **Page Object Model (POM)** pattern.

## Tech Stack

- **Python 3.10**
- **Playwright**
- **pytest** (built-in `page` fixture, Page Object fixtures and cart state management)
- **Allure** (`allure-pytest` and Allure CLI for generating and viewing test reports locally)

## Project Structure

```text
ecommerce-playwright-pytest/
├── pages/
│   ├── locators/
│   │   ├── base_locators.py      # Shared locators
│   │   ├── cart_locators.py      # Shopping cart page locators
│   │   ├── desks_locators.py     # Desks category page locators
│   │   └── product_locators.py   # Product detail page locators
│   ├── base_page.py              # Base class with Playwright wrappers, URL checks and shared actions
│   ├── desks_page.py             # Desks category Page Object (filters, sorting, categories menu)
│   ├── product_page.py           # Product detail Page Object (element checks, add to cart)
│   └── shop_cart.py              # Shopping cart Page Object (quantity, price, item removal, cleanup)
├── tests/
│   ├── test_cart_page.py         # Cart tests (product validation, quantity, price and deletion)
│   ├── test_desks_page.py        # Desks category tests (Legs filters, Sort By, categories menu)
│   └── test_product_page.py      # Product detail page and add-to-cart tests
├── .gitignore
├── conftest.py                   # pytest fixtures (Page Objects, cart_with_product, clean_cart)
├── README.md
└── requirements.txt
```

## Covered Scenarios

- **Product detail page:** validates product image, title, price and add-to-cart button
  visibility; adds a product to the cart; verifies the cart badge counter and redirects to `/shop/cart`.
- **Shopping cart:** verifies the added product, increments quantity with the `+` button,
  validates price recalculation and removes items from the cart.
- **Desks category:** filters products by attributes (`Legs`), changes ordering via
  `Sort By` and navigates the `Categories` dropdown menu.

## Fixtures (`conftest.py`)

- `page` - built-in `pytest-playwright` fixture that provides an isolated browser context and page for each test.
- `product_page`, `desks_page`, `cart_page` - return instances of `ProductPage`, `DesksPage` and `ShopCart`
  initialized with `page`.
- `clean_cart` - `yield` teardown fixture that opens the cart page after a test finishes and removes added items
  via `clear_cart()`.
- `cart_with_product` - precondition fixture for cart tests that opens the product page, adds the item to the cart,
  verifies the badge counter, navigates to the cart, and relies on `clean_cart` for post-test cleanup.

## Setup and Installation

1. Clone the repository and move into the project directory:

```bash
  git clone <repository-url>
  cd ecommerce-playwright-pytest
```

2. Create and activate a virtual environment (Windows PowerShell):

```powershell
    python -m venv venv
    .\venv\Scripts\Activate.ps1
```

On Linux / macOS:

```bash
    python3 -m venv venv
    source venv/bin/activate
```

3. Install Python dependencies and Playwright browsers:

```bash
    pip install -r requirements.txt
    playwright install chromium
```

## Running Tests

Run the full test suite in headless mode:

```bash
    pytest
```

Run tests with a visible browser window (`--headed`):

```bash
  pytest --headed
```

Run a specific test file:

```bash
    pytest tests/test_cart_page.py
    pytest tests/test_desks_page.py
    pytest tests/test_product_page.py
```

Run with slow motion for debugging (delay in milliseconds):

```bash
  pytest --headed --slowmo 500
```

## Allure Reports

1. Run tests and save Allure results:

```bash
  pytest --alluredir=allure-results
```

2. Open an interactive report locally:

```bash
  allure serve allure-results
```

3. Generate a static report (for example, to host on a web server):

```bash
  allure generate allure-results -o allure-report
```
