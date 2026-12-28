# ecommerce-selenium-pytest

Automated UI tests for the demo online store `http://testshop.qa-practice.com` built with **Python 3.10**, **Selenium**,
**pytest** and **Allure** using the **Page Object Model (POM)** pattern.

## Tech Stack

- **Python 3.10**
- **Selenium WebDriver** (Google Chrome)
- **pytest** (fixtures, browser session lifecycle and cart state management)
- **Allure** (`allure-pytest` and Allure CLI for generating and viewing test reports locally)

## Project Structure

```text
ecommerce-selenium-pytest/
├── pages/
│   ├── locators/
│   │   ├── base_locators.py      # Shared locators
│   │   ├── cart_locators.py      # Shopping cart page locators
│   │   ├── desks_locators.py     # Desks category page locators
│   │   └── product_locators.py   # Product detail page locators
│   ├── base_page.py              # Base class with explicit waits and shared actions
│   ├── desks_page.py             # Desks category Page Object (filters, sorting, categories menu)
│   ├── product_page.py           # Product detail Page Object (element checks, add to cart)
│   └── shop_cart.py              # Shopping cart Page Object (quantity, price, item removal, cleanup)
├── tests/
│   ├── test_cart_page.py         # Cart tests (product validation, quantity, price and deletion)
│   ├── test_desks_page.py        # Desks category tests (Legs filters, Sort By, categories menu)
│   └── test_product_page.py      # Product detail page and add-to-cart tests
├── .gitignore
├── conftest.py                   # pytest fixtures (driver, Page Objects, cart_with_product, clean_cart)
├── README.md
└── requirements.txt
```

## Covered Scenarios

- **Product detail page (`tests/test_product_page.py`):** validates product image, title, price and add-to-cart button 
visibility; adds a product to the cart; waits for the cart badge counter and redirects to `/shop/cart`.
- **Shopping cart (`tests/test_cart_page.py`):** verifies the added product, increments quantity with the `+` button, 
waits for price recalculation and removes items from the cart.
- **Desks category (`tests/test_desks_page.py`):** filters products by attributes (`Legs`), changes ordering via 
`Sort By` and navigates the `Categories` dropdown menu.

## Fixtures (`conftest.py`)

- `driver`- launches Chrome with `--unsafely-treat-insecure-origin-as-secure=http://testshop.qa-practice.com`.
- `product_page`, `desks_page`, `cart_page` - return instances of `ProductPage`, `DesksPage` and `ShopCart`.
- `clean_cart` - `yield` teardown fixture that opens the cart page after a test finishes and removes added items
via `clear_cart()`.
- `cart_with_product` - precondition fixture for cart tests that opens the product page, adds the item to the cart, 
waits for the badge counter, navigates to the cart, and relies on `clean_cart` for post-test cleanup.

## Setup and Installation

1. Clone the repository and move into the project directory:

```bash
 git clone <repository-url>
 cd ecommerce-selenium-pytest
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

3. Install dependencies:

```bash
 pip install -r requirements.txt
```

## Running Tests

Run the full test suite:

```bash
 pytest
```

Run a specific test file:

```bash
 pytest tests/test_cart_page.py
 pytest tests/test_desks_page.py
 pytest tests/test_product_page.py
```

Run with console output enabled (`print` statements):

```bash
 pytest -s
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