# tickets = []

# num_ticket = int(input("Enter number of tickets: "))




# for i in range(1, num_ticket+1):
#     ticket = {
#         "Ticket ID": int(input("Enter Ticket ID number: ")),
#         "Description": input("Enter ticket description: "),
#         "Priority": input("Enter ticket priority: high/low ")
#     }
#     tickets.append(ticket)

# high_priority_found = False
# for ticket in tickets:

    
#     if ticket['Priority'].lower() == "high":
#             print(f"\n{ticket["Ticket ID"]}\n{ticket["Description"]}\n{ticket["Priority"]}")
    
#             high_priority_found = True

# if high_priority_found == False:
#      print("No high priority ticket found!")
    

# print(f"Total number of tickets is {len(tickets)}")

tickets = []
num_tickets = int(input("Enter the number of tickets: "))
def create_ticket():
         ticket = {
                 "Ticket ID": int(input("Enter Ticket ID number: ")),
                 "Description": input("Enter ticket description: "),
                 "Priority": input("Enter ticket priority: high/low ")
             }
         return ticket


def display_ticket(ticket):
      print(f"Ticket Id: {ticket["Ticket ID"]}\nDescription: {ticket["Description"]}\nPriority: {ticket["Priority"]}")


for i in range(num_tickets):
        new_ticket = create_ticket()
        tickets.append(new_ticket)

# for ticket in tickets:
#         display_ticket(ticket)

def display_high_priority(tickets):
        high_priority_found = False
        for ticket in tickets:
                 if ticket["Priority"] == "high":
                                high_priority_found = True
                                display_ticket(ticket)

        if not high_priority_found:
                         print("No high priority tickets found!")
        

display_high_priority(tickets)