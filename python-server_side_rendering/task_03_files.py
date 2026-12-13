#!/usr/bin/python3
"""Flask application that displays product data from JSON or CSV files."""
import csv
import json
import os

from flask import Flask, render_template, request

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@app.route('/')
def home():
    """Render the home page."""
    return render_template('index.html')


@app.route('/about')
def about():
    """Render the about page."""
    return render_template('about.html')


@app.route('/contact')
def contact():
    """Render the contact page."""
    return render_template('contact.html')


@app.route('/items')
def items():
    """Read the items from items.json and render them in a list."""
    with open(os.path.join(BASE_DIR, 'items.json'), 'r') as file:
        data = json.load(file)
    return render_template('items.html', items=data.get('items', []))


def read_json_products():
    """Return the list of products stored in products.json."""
    with open(os.path.join(BASE_DIR, 'products.json'), 'r') as file:
        return json.load(file)


def read_csv_products():
    """Return the list of products stored in products.csv."""
    products = []
    with open(os.path.join(BASE_DIR, 'products.csv'), 'r',
              newline='') as file:
        for row in csv.DictReader(file):
            products.append({
                'id': int(row['id']),
                'name': row['name'],
                'category': row['category'],
                'price': float(row['price'])
            })
    return products


@app.route('/products')
def products():
    """Display products from a JSON or CSV file, optionally filtered by id."""
    source = request.args.get('source')
    product_id = request.args.get('id')

    if source == 'json':
        data = read_json_products()
    elif source == 'csv':
        data = read_csv_products()
    else:
        return render_template('product_display.html',
                               error='Wrong source')

    if product_id is not None:
        try:
            wanted_id = int(product_id)
        except ValueError:
            return render_template('product_display.html',
                                   error='Product not found')
        data = [product for product in data if product['id'] == wanted_id]
        if not data:
            return render_template('product_display.html',
                                   error='Product not found')

    return render_template('product_display.html', products=data)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
