import socket
from datetime import datetime


print("================================")
print("     NETWORK HEALTH CHECKER")
print("================================")


server = input("Enter server ip or hostname: ")


port = 443

print("\n Checking connectivity....")
print("Target: ", server)
print("Port: ", port)

print("Checking server: ", server)


start_time = datetime.now()


# check if port is reachable

try:
    connection = socket.create_connection(
        (server,port), timeout = 5
    )
    
    end_time = datetime.now()
    
    response_time = (end_time - start_time).total_seconds
    
    print("\nSTATUS: SUCCESS")
    print("Port 443 is OPEN")
    print("Response time:", response_time,"seconds")
    
    connection.close()
    
    
except socket.gaierror:
    print("\n Error: DNS rsolution failed")
    
except OSError as error:
    print("\nStatus: FAILED")
    print("Error ", error)
    

print("\nTroubleshooting Completed.")
    

