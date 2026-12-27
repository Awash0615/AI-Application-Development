import json

    
try:
    with open("tickets.json", "r") as file:
     tickets = json.load(file)
except FileNotFoundError:
    tickets = []
except json.JSONDecodeError:
    print("Invalid json file")
    raise
except Exception as e:
    print(f"Unexpected error, {e}")
    raise


num_tickets = int(input("Enter the number of tickets you want to enter: "))

def create_ticket():
     ticket = {
        "Ticket_ID": int(input("Enter ticket ID: ")),
        "Description": input("Enter ticket description: "),
        "Priority": input("Enter ticket priority: (high/low)").lower()
    }
     return ticket

for i in range(num_tickets):
     new_ticket = create_ticket()
     tickets.append(new_ticket)
    
with open("tickets.json", "w") as file:
      json.dump(tickets, file, indent=4)


for ticket in tickets:
    print(f"Ticket ID: {ticket['Ticket_ID']}\nTicket Description: {ticket['Description']}\nPriority: {ticket['Priority']}")