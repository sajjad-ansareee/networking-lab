### UDP
- **Client:**
  1. Socket creation
  2. `sendto`
  3. `recvfrom`
  4. Close socket
- **Server:**
  1. Socket creation
  2. `bind`
  3. `recvfrom`
  4. `sendto`
  5. `server.close()` after `while` loop

### TCP
- **Client:**
  1. Socket creation
  2. Connect with server address
  3. `sendall`
  4. `recv`
  5. Client close
- **Server:**
  1. Socket creation
  2. `bind`
  3. Connection make using `accept`
  4. Connection close (not socket)
