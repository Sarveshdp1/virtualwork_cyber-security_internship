# Port Status Checker

A simple Python program that checks whether a TCP port on a host is open or closed.

## Requirements
- Python 3

## How to run
1. Open this folder in Visual Studio Code.
2. Open the terminal.
3. Run:

   ```bash
   python port_checker.py
   ```

4. Enter an IP address or hostname.
5. Enter a port number between 1 and 65535.

## How it works
The program uses Python's built-in `socket` module to attempt a TCP connection. If the connection succeeds, the port is reported as open. Otherwise, it is reported as closed or not reachable.

The result can depend on the target host, network connection, firewall rules, and whether a service is listening on that port.

## Important
Only check systems and networks that you own or have permission to test. A failed connection does not always prove that a port is closed; a firewall or network issue may block the connection.
