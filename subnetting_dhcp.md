Every side of a router makes a subnet, so make one accordingly:

1. Make subnets and join them with the correct cable.
2. Assign IP addresses to PCs.
3. Assign the first usable IP address of the network to the connected router.
4. Assign the default gateway.
5. Turn on the port status for the router for every connection made.

### DHCP Steps
1. Open router CLI.
2. `enable`
3. `configure terminal` (`conf t`)
4. Set up each interface:
   ```cisco
   interface fastethernet0/0
   ip address 192.168.1.1 255.255.255.0
   no shutdown
   exit
   ```
5. Exclude the router IP:
   ```cisco
   ip dhcp excluded-address 192.168.1.1
   ```
6. Assign IPs and default gateway to PCs:
   ```cisco
   ip dhcp pool <name>
   network 192.168.1.0 255.255.255.0
   default-router 192.168.1.1
   exit
   ```
7. `exit`
8. In every connected PC, set IP configuration to **DHCP**.
