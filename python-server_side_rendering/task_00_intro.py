#!/usr/bin/python3
"""Module that generates personalized invitation files from a template."""
import logging
import sys

logging.basicConfig(level=logging.INFO, stream=sys.stdout,
                    format="%(message)s")

PLACEHOLDERS = ["name", "event_title", "event_date", "event_location"]


def generate_invitations(template, attendees):
    """Generate output_X.txt files from a template and a list of attendees.

    Args:
        template (str): text containing {placeholders}.
        attendees (list): list of dictionaries with the data to fill in.
    """
    if not isinstance(template, str):
        logging.error("Invalid input type for template: expected str, "
                      "got %s", type(template).__name__)
        return
    if not isinstance(attendees, list):
        logging.error("Invalid input type for attendees: expected a list "
                      "of dictionaries, got %s", type(attendees).__name__)
        return
    if not all(isinstance(attendee, dict) for attendee in attendees):
        logging.error("Invalid input type for attendees: expected a list "
                      "of dictionaries, found a non-dictionary item")
        return

    if template.strip() == "":
        logging.error("Template is empty, no output files generated.")
        return
    if len(attendees) == 0:
        logging.error("No data provided, no output files generated.")
        return

    for index, attendee in enumerate(attendees, start=1):
        content = template
        for key in PLACEHOLDERS:
            value = attendee.get(key)
            if value is None or value == "":
                value = "N/A"
            content = content.replace("{" + key + "}", str(value))
        filename = "output_{}.txt".format(index)
        try:
            with open(filename, "w") as file:
                file.write(content)
        except OSError as error:
            logging.error("Could not write %s: %s", filename, error)
