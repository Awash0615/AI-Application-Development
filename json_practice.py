import json

ticket = {
    "ticket_id": 101,
    "description": "printer not working",
    "priority": "high"
}

json_ticket = json.dumps(ticket)

print(json_ticket)
print(type(json_ticket))

python_ticket = json.loads(json_ticket)

print(python_ticket)
print(type(python_ticket))

with open("ticket.json", "w") as file:
    json.dump(ticket, file, indent=4)

with open("ticket.json", "r") as file:
    loaded_ticket = json.load(file)

print(loaded_ticket)
print(type(loaded_ticket))