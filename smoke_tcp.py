import socket

HOST = "127.0.0.1"
PORT = 5001  # Greenlee
CMD = "MEASURE_GREENLEE -get_measurement"

with socket.create_connection((HOST, PORT), timeout=2) as s:
    s.sendall(CMD.encode("utf-8"))
    raw = s.recv(4096).decode("utf-8").strip()

print("Raw response:", raw)
