import requests
url = "https://jsonplaceholder.typicode.com/posts"

tickets = []

while True:
      try:
           num_tickets = int(input("Enter the number of tickets you want to enter: "))
           if num_tickets <= 0:
                 print("Number of tickets should be greater than zero!")
                 continue
           else:
                 break
      except ValueError:
            print("Invalid input! Please try again!")

def create_ticket():
    while True:
        try:
                ticket = {
                        'ticket_id': int(input("Enter ticket ID: ")),
                        'description': input("Enter ticket description: "),
                        'priority': input("Enter ticket priority, (high/low): ").lower() 
                    }
                if ticket['priority'] not in ['high','low']:
                      print("Please enter high/low!")
                      continue
                else:
                      break
        except ValueError:
                print("Invalid input! Please try again!")    
    return ticket

for i in range(num_tickets):
    new_ticket = create_ticket()
    tickets.append(new_ticket)

for ticket in tickets:
            try:
                response = requests.post(url, json=ticket, timeout=5)
                response.raise_for_status()
                print(response.status_code)
                post = response.json()
                print(f"Json ID: {post['id']}")
                
            except requests.exceptions.RequestException as e:
                print(f"Failed to submit tickets: {e}")
            