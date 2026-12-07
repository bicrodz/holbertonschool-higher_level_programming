#!/usr/bin/python3
"""Fetch posts from JSONPlaceholder, print their titles and save them to CSV."""
import csv
import requests

URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_and_print_posts():
    """Fetch all posts, print the status code and each post title."""
    response = requests.get(URL)
    print("Status Code: {}".format(response.status_code))
    if response.status_code == 200:
        for post in response.json():
            print(post["title"])


def fetch_and_save_posts():
    """Fetch all posts and save their id, title and body to posts.csv."""
    response = requests.get(URL)
    if response.status_code == 200:
        posts = [{"id": post["id"], "title": post["title"],
                  "body": post["body"]} for post in response.json()]
        with open("posts.csv", "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "title", "body"])
            writer.writeheader()
            writer.writerows(posts)
