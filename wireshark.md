## Wireshark Display Filters

**Wireshark Display Filters** (the ones you type in the filter bar) let you show only the packets you care about. They are different from *capture filters* (which decide what is saved while capturing). Most exam questions ask for **display filters**.

### Core Syntax Rules
- Field names are lowercase with dots: `ip.addr`, `tcp.port`, `eth.src`, `dns`, `http`
- Comparison: `==`, `!=`, `>`, `<`, `>=`, `<=`
- Logical: `&&` (and), `||` (or), `!` (not)
- Membership: `ip.addr == 1.2.3.4` matches **either** source **or** destination
- Specific direction: `ip.src == ...` or `ip.dst == ...`
- Protocol presence: just write the protocol name (`dns`, `http`, `tcp`, `udp`)

### Important Filter Fields (Brief Explanations)

| Category | Field | Meaning |
| :--- | :--- | :--- |
| **IP** | `ip.addr` | Source **or** destination IP |
| | `ip.src` | Source IP only |
| | `ip.dst` | Destination IP only |
| | `ip.proto` | Protocol number (6=TCP, 17=UDP) |
| **Ethernet / MAC** | `eth.addr` | Source **or** destination MAC |
| | `eth.src` | Source MAC only |
| | `eth.dst` | Destination MAC only |
| **TCP** | `tcp.port` | Source **or** destination port |
| | `tcp.srcport` | Source port only |
| | `tcp.dstport` | Destination port only |
| | `tcp.flags.syn` | SYN flag set |
| | `tcp.flags.ack` | ACK flag set |
| **UDP** | `udp.port`, `udp.srcport`, `udp.dstport` | Same idea as TCP |
| **Application** | `dns`, `http`, `http.request`, `http.response` | Protocol presence |
| **Frame** | `frame.len`, `frame.number` | Packet size / number |

---

### Practice Questions (Exam Style) + Solutions

**1.** Filter packets that use the **DNS** protocol and do **not** contain the IP address `128.238.28.160` in either source or destination.  
**Solution:**
```wireshark
dns && !(ip.addr == 128.238.28.160)
```

**2.** Show only packets whose **source IP** is `192.168.1.102`.  
**Solution:**
```wireshark
ip.src == 192.168.1.102
```

**3.** Show packets going **to** the IP `128.119.245.12` (destination only).  
**Solution:**
```wireshark
ip.dst == 128.119.245.12
```

**4.** Filter packets that have **TCP** port 80 (either source or destination).  
**Solution:**
```wireshark
tcp.port == 80
```

**5.** Show only packets whose **source TCP port** is 4247.  
**Solution:**
```wireshark
tcp.srcport == 4247
```

**6.** Filter packets that use the **HTTP** protocol **and** come from MAC address `00:08:74:4f:36:23`.  
**Solution:**
```wireshark
http && eth.src == 00:08:74:4f:36:23
```

**7.** Show packets that contain the MAC address `00:06:25:da:af:73` in **either** source or destination.  
**Solution:**
```wireshark
eth.addr == 00:06:25:da:af:73
```

**8.** Filter packets that are **DNS** queries **or** responses but **exclude** any packet whose destination IP is `8.8.8.8`.  
**Solution:**
```wireshark
dns && !(ip.dst == 8.8.8.8)
```

**9.** Show only **TCP SYN** packets (connection attempts).  
**Solution:**
```wireshark
tcp.flags.syn == 1 && tcp.flags.ack == 0
```
*(or simply `tcp.flags.syn == 1` if the question is less strict)*

**10.** Filter packets larger than 500 bytes that use the **UDP** protocol.  
**Solution:**
```wireshark
udp && frame.len > 500
```

**11.** Show packets that talk to **or** from IP `10.0.0.5` **and** use port 53 (DNS).  
**Solution:**
```wireshark
ip.addr == 10.0.0.5 && udp.port == 53
```

**12.** Exclude all packets that have source IP `192.168.1.1` **or** destination IP `192.168.1.1`.  
**Solution:**
```wireshark
!(ip.addr == 192.168.1.1)
```

**13.** Show HTTP **requests** only (not responses).  
**Solution:**
```wireshark
http.request
```

**14.** Filter packets whose destination MAC is `00:06:25:da:af:73` **and** protocol is TCP.  
**Solution:**
```wireshark
eth.dst == 00:06:25:da:af:73 && tcp
```

**15.** Show packets that do **not** use IP address `128.238.28.160` as source **and** do not use it as destination (same meaning as question 1 style).  
**Solution:**
```wireshark
!(ip.src == 128.238.28.160) && !(ip.dst == 128.238.28.160)
```
*(or the shorter form `!(ip.addr == 128.238.28.160)`)*

---

### Quick Tips for Exam Questions
- When the question says “either source or destination” → use `ip.addr` / `eth.addr` / `tcp.port`.
- When it says “source only” or “from” → use `ip.src` / `eth.src` / `tcp.srcport`.
- When it says “destination only” or “to” → use `ip.dst` / `eth.dst` / `tcp.dstport`.
- “Do not have / exclude / not containing” → put `!` or `!( ... )` around the condition.
- Combining conditions → `&&` for AND, `||` for OR.
- Protocol name alone (`dns`, `http`, `tcp`) means “this protocol is present in the packet”.

Practice writing the filters yourself first, then check against the solutions. This covers the common patterns that appear in Wireshark lab / exam questions.
