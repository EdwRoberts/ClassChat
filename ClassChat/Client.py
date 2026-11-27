#Imports
import socket
import sys
import threading

#Define Host IP address & Port Number
HOST = '127.0.0.1'
PORT = 1234 #Arbitary unused port number

#Listen for messages sent to client from server and print on console
def listenForMessage(client):
    while True:
        message = client.recv(2048).decode('utf-8')
        print(message)

#Send message to server
def sendMessage(client):
    while True:
        message = input()
        if message != '':
            client.sendall(message.encode('utf-8'))
        else: 
            exit

#Send user data to server when client connects 
def sendDataToServer(client):
    username = input('Enter a username: ')

    if username != '':
        client.sendall(username.encode('utf-8'))
    else:
        print('Username cannot be null')
        sys.exit(1) #Graceful exit
    threading.Thread(target=listenForMessage, args=(client, )).start()
    sendMessage(client)

#Main Function
def main():
    #Create client socket with IPv4 address family and TCP
    clientSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    #Connecting to server
    clientSock.connect((HOST, PORT))

    #Send User data to server
    sendDataToServer(clientSock)

  

#Automatically execute main function upon running script
if __name__ == '__main__':
    main()

        