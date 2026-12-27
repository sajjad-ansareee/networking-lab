# 12. BGP Configuration

BGP routes **between autonomous systems (AS)**. These steps use your Lab 12 topology:

```
PC0 ── R1 (AS 1) ══ serial ══ R2 (AS 71) ══ serial ══ R3 (AS 79) ── PC2
```

**Step 1: Build the topology.** Use 1841 routers with a serial module (WIC-2T; power off the router to insert it). Connect router to router with serial cables, and PC to router with a cross-over cable.

**Step 2: Configure the PCs.**

| PC | IP | Mask | Gateway |
|---|---|---|---|
| PC0 | 10.0.0.2 | 255.0.0.0 | 10.0.0.1 |
| PC2 | 40.0.0.2 | 255.0.0.0 | 40.0.0.1 |

**Step 3: Configure the router interfaces.** BGP neighbors can't connect until the links are up. The lab doesn't show the serial masks, so I've assumed /16.

R1:
```cisco
enable
configure terminal
interface fastethernet0/0
ip address 10.0.0.1 255.0.0.0
no shutdown
exit
interface serial0/0/0
ip address 172.16.0.1 255.255.0.0
clock rate 64000
no shutdown
exit
```

R2:
```cisco
enable
configure terminal
interface serial0/0/0
ip address 172.16.0.2 255.255.0.0
no shutdown
exit
interface serial0/0/1
ip address 172.14.0.1 255.255.0.0
clock rate 64000
no shutdown
exit
```

R3:
```cisco
enable
configure terminal
interface serial0/0/0
ip address 172.14.0.2 255.255.0.0
no shutdown
exit
interface fastethernet0/0
ip address 40.0.0.1 255.0.0.0
no shutdown
exit
```

`clock rate` goes only on the **DCE** end of a serial cable (the end with the clock icon).

**Step 4: Configure BGP** (continue in config mode).

R1:
```cisco
router bgp 1
neighbor 172.16.0.2 remote-as 71
network 10.0.0.0 mask 255.0.0.0
exit
do write
```

R2:
```cisco
router bgp 71
neighbor 172.16.0.1 remote-as 1
neighbor 172.14.0.2 remote-as 79
exit
do write
```

R3:
```cisco
router bgp 79
neighbor 172.14.0.1 remote-as 71
network 40.0.0.0 mask 255.0.0.0
exit
do write
```

- `router bgp <AS>`: starts BGP using **this router's own** AS number.
- `neighbor <IP> remote-as <AS>`: names the peer's IP and **the peer's** AS. BGP doesn't discover neighbors by itself, so configure both sides.
- `network <IP> mask <mask>`: advertises a network. It takes a **subnet mask, not a wildcard** (unlike OSPF), and must match a route in the routing table.

Your manual also puts `network 40.0.0.0` on R2. I left it out because 40.0.0.0 isn't directly connected to R2, which learns it from R3 through BGP. Ask your instructor if they expect that line.

**Step 5: Verify.**

| Command (from `R1#`) | What you should see |
|---|---|
| `show ip bgp summary` | A number under `State/PfxRcd`, not `Idle` or `Active` |
| `show ip bgp neighbors` | BGP state = `Established` |
| `show ip route` | 40.0.0.0/8 marked `B` |
| `show ip protocols` | BGP 1 with its neighbor listed |

**Step 6: Test.** From PC0, run `ping 40.0.0.2`. The first packet may time out because of ARP.

**If it fails**, check `show ip interface brief` (both status columns should be `up`), then check the neighbor IPs and AS numbers.
