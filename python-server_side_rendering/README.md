# Python - Server-Side Rendering
- `task_00_intro.py` and `template.txt`: `generate_invitations(template, attendees)` creates `output_X.txt` invitation files from a template, with error handling and "N/A" for missing data.
- `task_01_jinja.py` and `templates/`: Flask app (port 5000) with routes `/`, `/about` and `/contact`, rendered with Jinja templates that share `header.html` and `footer.html` through `{% include %}`.
- `task_02_logic.py`, `items.json` and `templates/items.html`: Flask route `/items` that reads a list from `items.json` and renders it with Jinja `{% for %}` / `{% if %}` (shows "No items found" when the list is empty).
- `task_03_files.py`, `products.json`, `products.csv` and `templates/product_display.html`: Flask route `/products?source=json|csv[&id=N]` that reads products from a JSON or CSV file, filters by id and shows "Wrong source" / "Product not found" errors.
- `create_db.py` and `products.db`: SQLite database with a `Products` table and example data.
- `task_04_db.py`: `/products?source=json|csv|sql[&id=N]` also reads products from the SQLite database, using the same `product_display.html` template.
