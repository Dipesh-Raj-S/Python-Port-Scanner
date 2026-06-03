import socket
import argparse
import threading

parser=argparse.ArgumentParser() #Parser = Object that understands command-line arguments
parser.add_argument("--host",required=True) #My program accepts:  --host,, and this must field reqd
parser.add_argument("--start_port")
parser.add_argument("--end_port")
args = parser.parse_args()

host_name=args.host
st_port=int(args.start_port)
end_port=int(args.end_port)


ip_addr=socket.gethostbyname(host_name)
print(ip_addr)

def scan_port(ip_addr,i):
    
    client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client_socket.settimeout(1) #1 seconnd timeout

    try:
        client_socket.connect((ip_addr,i))
        print(f"port {i} - opened")

        try:
            content=client_socket.recv(1024).decode()  #for banner
            print(f"port {i} - opened\n service: {content}")  #port 22 - opened SSH-2.0-OpenSSH_6.6.1p1 Ubuntu-2ubuntu2.13
                                                # SSH-2.0-OpenSSH_6.6.1p1 Ubuntu-2ubuntu2.13 is called as banner
        #client_socket.close()

        except socket.timeout:
            print("no banner received")

    except socket.timeout:
        pass
        #print(f"port {i} - timeout")
        #client_socket.close()
    #except:
        #print(f"port {i} - closed")
        #client_socket.close()
    finally:
        client_socket.close()    
"""
for i in range(st_port,end_port + 1):
    scan_port(ip_addr,i)
    """
threads = []

for port in range(st_port, end_port + 1):

    thread = threading.Thread(target=scan_port,args=(ip_addr, port))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("\nScan Complete")