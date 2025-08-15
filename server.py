import socket

users = []  # [{'name','password','scores'}] -> Data Structure list of objects (Dictionaries)
questions = [
    {'question': '(A + B) * (A + B)',
     'options': ["A*A + B*B", "A*A + A*B + B*B", "A*A + 2*A*B + B*B"],
     'answer': 3},
    {'question': '(A + B) * (A - B)',
     'options': ["A*A + 2*B*B", "A*A - B*B", "A*A - 2*A*B + B*B"],
     'answer': 2},
    {'question': 'sin(x)*sin(x) + cos(x)*cos(x)',
     'options': ["1", "2", "3"],
     'answer': 1}
]

def send(c, msg):
    c.send((msg + "\n").encode())

def recv(c):
    return c.recv(1600).decode().strip()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 10000))
server.listen(1)
print("Server running on port 10000...\n")

while True:
    print("Waiting for a connection...")
    client, address = server.accept()
    print(f"Connected from {address}\n")

    send(client, "Welcome to Math Quiz!")
    while True:  # Main menu
        send(client, "What do you want to do today?\n1. Register\n2. Login\n3. Exit")
        ans = recv(client)
        if not ans:
            send(client, "Please enter a valid choice.")

        # Register
        if ans == "1":
            send(client, "Enter Your Name")
            name = recv(client)
            if not name:
                send(client, "Name cannot be empty.")
                continue

            send(client, "Enter Your Password")
            password = recv(client)
            if not password:
                send(client, "Password cannot be empty.")
                continue

            users.append({'name': name, 'password': password, 'scores': []})
            send(client, f"User {name} registered successfully.")

        # Login
        elif ans == "2":
            send(client, "Enter Your Name")
            name = recv(client)
            send(client, "Enter Your Password")
            password = recv(client)

            user = None
            for u in users:
                if u['name'] == name and u['password'] == password:
                    user = u
                    break

            if user:
                send(client, f"Hello {name}!")
                while True:  # User menu
                    send(client, "1. Take Test\n2. View Score\n3. Logout")
                    choice = recv(client)
                    if not choice:
                        send(client, "Please enter a valid choice.")
                        continue

                    # Take Test
                    if choice == "1":
                        score = 0
                        for q in questions:
                            msg = q['question'] + "\n\n"
                            for i, opt in enumerate(q['options'], start=1):
                                msg += f"{i}. {opt}\n"
                            msg += "Your answer:"
                            send(client, msg)

                            ans_q = recv(client)
                            if ans_q.isdigit() and int(ans_q) == q['answer']:
                                score += 1

                        user['scores'].append(score)
                        send(client, f"You scored {score} / {len(questions)}")

                    # View Score
                    elif choice == "2":
                        if user['scores']:
                            scores_str = "/3, ".join(map(str, user['scores']))
                            send(client, f"Your scores: [{scores_str}/3]")
                        else:
                            send(client, "No scores yet.")

                    # Logout
                    elif choice == "3":
                        send(client, "Logged out.")
                        break
                    else:
                        send(client, "Invalid choice.")

            else:
                send(client, "Invalid UserName or Password.")

        # Exit
        elif ans == "3":
            send(client, "Goodbye!")
            break

        else:
            send(client, "Invalid choice.")

    client.close()
    print("Connection closed.\n")

