#Imports
import socket
import sys
import threading
import select

#Define Host IP address & Port Number
HOST = '127.0.0.1'
PORT = 1234 #Arbitary unused port number

#Main Function
def main():
    #Create client socket with IPv4 address family and TCP
    clientSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    #Connecting to server
    clientSock.connect((HOST, PORT))

    #Send username data to server
    username = input('Enter a username: ').strip()
    if not username:
        print('Username cannot be empty')
        sys.exit(1)
    clientSock.sendall(username.encode('utf-8'))

    # Wait for the ACK message from server
    ack = clientSock.recv(2048).decode('utf-8')
    print(ack + '\n')

    #I/O Multiplexing, send and receive messages simultaneously
    while True:
        readable, writable, error = select.select([clientSock, sys.stdin], [], [])
        for src in readable: 
            if src is clientSock: #Recieved data from server
                data = clientSock.recv(2048)
                if not data: #If data is empty than server has closed connection
                    print('Server closed the connection')
                    sys.exit(1) #Graceful exit
                print(data.decode('utf-8'), end='') #Else print what was recieved froms server
            else: #Keyboard input
                line = sys.stdin.readline().strip()
                if line == '/quit': #'/quit' command exits connection
                    clientSock.close()
                    sys.exit(1) #Graceful exit
                if line == '/commands': #'/commands' for a list of commands
                    print('/quit, /list, /commands')
                if line: #Else send message to server
                    clientSock.sendall(line.encode('utf-8'))
  
#Automatically execute main function upon running script
if __name__ == '__main__':
    main()

        