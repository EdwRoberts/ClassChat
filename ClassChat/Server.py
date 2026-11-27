#Imports
from pydoc import cli
import socket
import threading

#Define Host IP address & Port Number
HOST = '127.0.0.1'
PORT = 1234 #Arbitary unused port number
clientsArr = [] #All currently connected clients

#Listen for messages from client
def detectMessages(client, username):
    while True:
        response = client.recv(2048).decode('utf-8')
        if response != '':
            message = '[' + username + ']' +': ' + response
            broadcast(message) #Send Message to other connected clients

        else:
            pass

#Function to message single client
def messageClient(client, message):
    client.sendall(message.encode())

 
#Broadcast message to all currently connected clients
def broadcast(message):
    for user in clientsArr:
        messageClient(user[1], message)

#Function to handle client
def handleClient(client):
    
    #Listen for client joined message
    while True:
        username = client.recv(2048).decode('utf-8')
        if username !='':
            clientsArr.append((username,client)) #Add to connected clients array/list
            messageClient(client, 'Connection Successful ') #ACK Message
            broadcast(f'{username} has joined')
            break
        else: 
            print("Client username is null")

    #Create a new thread for listening for new messages
    threading.Thread(target=detectMessages, args=(client, username)).start()

#Main Function
def main():
    #Create server socket with IPv4 address family and TCP
    serverSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    #Try-Catch Block for binding socket
    try:
        serverSock.bind((HOST, PORT))
    except :
        print(f"Unable to bind to host {HOST} and port {PORT}")

    #While loop that listens for client connections
    serverSock.listen()
    while True:
        client, address = serverSock.accept()
        print(f"Connection from client: {address}")

        threading.Thread(target=handleClient, args=(client, )).start() #Create new thread

#Automatically execute main function upon running script
if __name__ == '__main__':
    main()


