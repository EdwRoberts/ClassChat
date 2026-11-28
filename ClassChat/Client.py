#Imports
from imaplib import Commands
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

    #Helper thread that turns keyboard input into socket data because sys.stdin in while loop causes an error
    keyboardReceive, keyboardSend = socket.socketpair()


    #Function that allows us to read the keyboard
    def readKeyboard():
        while True:
            line = sys.stdin.readline()
            if not line:
                break
            keyboardSend.sendall(line.encode('utf-8'))

    threading.Thread(target=readKeyboard, daemon=True).start() #Begin thread that listens for keyboard input

    #I/O Multiplexing, send and receive messages simultaneously
    while True:
        readable, writable, error = select.select([clientSock, keyboardReceive], [], []) 
        for src in readable:
            if src is clientSock: #Case: data is recieved from server
                data = clientSock.recv(2048)
                if not data: #if data is empty connection has been closed
                    print('Server closed the connection')
                    sys.exit(1) #graceful exit
                print(data.decode('utf-8')) #Else print recieved data
            else: #Case: data entered from keyboard
                for line in keyboardReceive.recv(2048).decode('utf-8').splitlines():
                    line = line.strip()
                    if line == '/quit': #'/quit' command to exit 
                        clientSock.close()
                        sys.exit(0)
                    elif line == '/commands': #'/commands' to display a list of commands
                        print('/quit, /list, /commands, @username message')
                    elif line: #Else send data to server
                        clientSock.sendall(line.encode('utf-8'))
  
#Automatically execute main function upon running script
if __name__ == '__main__':
    main()

        