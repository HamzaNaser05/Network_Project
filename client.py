import socket

def get_input(prompt="> "):
    while True:
        ans = input(prompt).strip()
        if ans:
            return ans
        print("(Please enter something)")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 10000))

while True:
    data = client.recv(1600).decode()
    if not data:
        break
    print(data)

    if any(x in data.lower() for x in [ "enter","answer", "do today", "logout"]):
        ans = get_input()
        client.send(ans.encode())

        if ("do today" in data.lower() and ans == "3") or ans.lower() in ["exit", "quit"]:
            break

print(client.recv(1600).decode())
client.close()
print("Disconnected from server")
