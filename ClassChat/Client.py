#Imports
from http import client
from pydoc import cli
import socket
import threading

#Define Host IP address & Port Number
HOST = '127.0.0.1'
PORT = 1234 #Arbitary unused port number

#Main Function
def main():
    #Create client socket with IPv4 address family and TCP
    clientSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    #Connecting to server
    clientSock.connect((HOST, PORT))


#Automatically execute main function upon running script
if __name__ == '__main__':
    main()


#Client Info
name = input("Enter display name: ")


        