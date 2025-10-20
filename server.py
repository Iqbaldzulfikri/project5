import socket
import threading

HOST = '127.0.0.1'
PORT = 55555        


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []     
nicknames = []   


def broadcast(message):
    for client in clients:
        try:
            client.send(message)
        except:
            
            index = clients.index(client)
            clients.remove(client)
            client.close()
            nickname = nicknames[index]
            nicknames.remove(nickname)
            broadcast(f"{nickname} telah keluar dari chat.\n".encode('utf-8'))


def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            
            index = clients.index(client)
            clients.remove(client)
            client.close()
            nickname = nicknames[index]
            nicknames.remove(nickname)
            broadcast(f"{nickname} keluar dari chat.\n".encode('utf-8'))
            break


def receive():
    print("Server sedang berjalan dan menunggu koneksi...")
    while True:
        client, address = server.accept()
        print(f"Tersambung dengan {str(address)}")

        client.send("NICK".encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')
        nicknames.append(nickname)
        clients.append(client)

        print(f"Nama client: {nickname}")
        broadcast(f"{nickname} bergabung dalam chat!\n".encode('utf-8'))
        client.send("Terhubung ke server!\n".encode('utf-8'))

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

receive()
