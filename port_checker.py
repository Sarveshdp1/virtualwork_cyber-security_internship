import socket

def check_port():
    print("=" * 40)
    print("          PORT STATUS CHECKER")
    print("=" * 40)

    host = input("Enter IP address or hostname: ").strip()

    try:
        port = int(input("Enter port number (1-65535): "))

        if not 1 <= port <= 65535:
            print("Please enter a port number between 1 and 65535.")
            return

        print("\nChecking port...")

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(3)
            result = client.connect_ex((host, port))

        if result == 0:
            print(f"Port {port} on {host} is OPEN.")
        else:
            print(f"Port {port} on {host} is CLOSED or not reachable.")

    except ValueError:
        print("Invalid input. Please enter a valid port number.")
    except socket.gaierror:
        print("Could not find the host. Check the IP address or hostname.")
    except socket.timeout:
        print("The connection timed out. The host may not be reachable.")
    except OSError as error:
        print(f"Connection error: {error}")


if __name__ == "__main__":
    check_port()
