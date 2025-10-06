import socket
import threading

target = "www.praktycznyegzamin.pl"
port = 80
max_threads = 1000

def test_connection():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        s.connect((target, port))
        request = (
            "GET / HTTP/1.1\r\n"
            f"Host: {target}\r\n"
            "Connection: close\r\n\r\n"
        ).encode()
        s.send(request)
        response = s.recv(1024)
        print(f"Odpowiedź: {response[:200]}...")
        s.close()
    except Exception as e:
        print(f"Błąd: {e}")

for _ in range(max_threads):
    thread = threading.Thread(target=test_connection)
    thread.start()