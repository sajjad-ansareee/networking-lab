import threading

active_workers = 0
lock = threading.Lock()

def handle_job(connection, client_address) -> None:
    global active_workers
    with lock:
        active_workers += 1
    try:
        # do work
        pass
    finally:
        with lock:
            active_workers -= 1

client_address = ('189.69.67.2', 3001)	# got from accept
t1 = threading.Thread(target = handle_job, args = client_address)
t1.start()
t1.join()
