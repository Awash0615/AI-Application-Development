import os
import json

if os.path.exists("tickets.json"):
    with open("tickets.json", "r") as file:
        tickets = json.load(file)
else:
    tickets = []
