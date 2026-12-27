## 14. NAT Configuration

NAT swaps private addresses for a public one as traffic leaves your network. These steps use **PAT (NAT overload)**, where all PCs share one public IP.

**Step 1: Build the topology.** Use two 2911 routers, a 2960 switch, two PCs and a server. Use straight-through cables for PC to switch and switch to router, and cross-over cables for Router0 to ISP and ISP to server.

**Step 2: Set the PC and server addresses.** All masks are 255.255.255.0.

| Device | IP | Gateway |
|---|---|---|
| PC0 | 192.168.20.2 | 192.168.20.1 |
| PC1 | 192.168.20.3 | 192.168.20.1 |
| Server | 8.8.8.8 | 8.8.8.1 |

**Step 3: Configure Router0 interfaces.** Match the port names to your cabling.

```cisco
enable
configure terminal
interface gigabitethernet0/0
ip address 192.168.20.1 255.255.255.0
ip nat inside
no shutdown
exit
interface gigabitethernet0/1
ip address 200.100.50.1 255.255.255.252
ip nat outside
no shutdown
exit
```

`ip nat inside` marks the private side, and `ip nat outside` marks the public side.

**Step 4: Add a default route on Router0**, so unknown destinations go to the ISP.

```cisco
ip route 0.0.0.0 0.0.0.0 200.100.50.2
```

**Step 5: Choose who gets translated.**

```cisco
access-list 1 permit 192.168.20.0 0.0.0.255
```

This uses a **wildcard mask**, like OSPF.

**Step 6: Turn on PAT.**

```cisco
ip nat inside source list 1 interface gigabitethernet0/1 overload
exit
write memory
```

Addresses matching list 1 are translated to the outside interface's IP. `overload` tells them apart by port number.

**Step 7: Configure the ISP router.**

```cisco
enable
configure terminal
interface gigabitethernet0/0
ip address 200.100.50.2 255.255.255.252
no shutdown
exit
interface gigabitethernet0/1
ip address 8.8.8.1 255.255.255.0
no shutdown
exit
exit
write memory
```

The ISP needs **no route to 192.168.20.0**, because it only ever sees 200.100.50.1.

**Step 8: Test.** From PC0, run `ping 8.8.8.8`, or open `http://8.8.8.8` in its web browser.

**Step 9: Verify on Router0** (right after the ping).

```cisco
show ip nat translations
show ip nat statistics
```

You should see `192.168.20.x` as **inside local** and `200.100.50.1` as **inside global**.
