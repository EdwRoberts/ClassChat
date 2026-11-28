#Imports
import sys
import socket
import threading

#Define Host IP address & Port Number
HOST = '127.0.0.1'
PORT = 1234 #Arbitary unused port number
clientsArr = {} #All currently connected clients
lock = threading.Lock() #threading locking

#Function to message single client
def messageClient(client, message):
    try:
        client.sendall((message + '\n').encode())
        return True
    except OSError:
        return False


 
#Broadcast message to all currently connected clients
def broadcast(message, exclude=None):
    with lock:
        targets = [s for n, s in clientsArr.items() if n != exclude] #For all items with non-empty usernames
    for s in targets:
        messageClient(s, message)

#Function to handle client
def handleClient(client):
    username = None
    try:
        name = client.recv(2048).decode().strip()
        #Check if username already exists or is in clientsArr already, if not set username
        with lock:
            if not name or name in clientsArr:
                messageClient(client, 'Error: Username empty or already taken')
                return
            clientsArr[name] = client
            username = name
        messageClient(client, 'ACK: connection successful') #ACK Message
        broadcast(f'{username} has joined', exclude=username)

        while True:
            data = client.recv(2048)

            #If sent data is empt break loop and disconnect client
            if not data: 
                break
            text = data.decode().strip()

            #Messaging other users
            if text.startswith('@'):  #"@bob hello"
                target, _, body = text[1:].partition(' ') #Partition Message into body text and username
                with lock:
                    dest = clientsArr.get(target)
                if dest is None: #If username doesn't exist in clients Arr
                    messageClient(client, f'ERROR: {target} is not online')
                else:
                    messageClient(dest, f'[{username} -> you]: {body}')
            elif text == '/list': #Command to ask server who is online
                with lock:
                    messageClient(client, 'Online: ' + ', '.join(clientsArr))
            else: #If a specific target client isn't named message all clients connected
                broadcast(f'[{username}]: {text}', exclude=username)
    #Catch any OS level errors thrown
    except OSError:
        pass
    #Broadcast to chat when a user leaves
    finally:
        if username:
            with lock:
                clientsArr.pop(username, None)
            broadcast(f'{username} has left')
        client.close()

#Main Function
def main():
    #Create server socket with IPv4 address family and TCP
    serverSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    #Try-Catch Block for binding socket
    try:
        serverSock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) #Allow server to immediatly reuse PORT after progam exit/crash
        serverSock.bind((HOST, PORT))
    except OSError: #Catch any OS level errors thrown
        print(f"Unable to bind to host {HOST} and port {PORT}")
        sys.exit(1) #Exit gracefully upon the inability to bind server to HOST, PORT
    print(f'Server started successfully: {(HOST, PORT)}')
        

    #While loop that listens for client connections
    serverSock.listen()
    while True:
        client, address = serverSock.accept()
        print(f"Connection from client: {address}")

        threading.Thread(target=handleClient, args=(client, )).start() #Create new thread

#Automatically execute main function upon running script
if __name__ == '__main__':
    main()


