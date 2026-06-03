# Python Port Scanner

A multithreaded TCP port scanner built in Python that scans a target host for open ports and attempts service banner grabbing for basic service identification.

## Features

* Hostname to IP resolution
* Custom port range scanning
* TCP connect scanning using Python sockets
* Service banner grabbing
* Multithreaded scanning for improved performance
* Command-line interface using argparse
* Connection timeout handling

## Technologies Used

* Python
* socket
* threading
* argparse

## Example Usage

```bash
python main.py --host scanme.nmap.org --start_port 1 --end_port 1000
```

## Learning Objectives

This project was built to strengthen understanding of:

* TCP/IP networking
* Socket programming
* Port scanning techniques
* Service fingerprinting
* Concurrent programming with threads
* Building command-line security tools
