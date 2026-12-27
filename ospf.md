```cisco
enable
configure terminal
router ospf 1
network 192.168.1.0 0.0.0.255 area 0
network 10.0.0.0 0.0.0.3 area 0
exit
do write
```
> **Note:** `do write` is extremely important so the configuration persists after a restart.

### General Scheme
- `router ospf <process-id>`
- `network <IP> <wildcard> area <area-id>`
- Wildcard mask is the complement (inverse) of the subnet mask.

| Command | Purpose | Expected Healthy Output |
| :--- | :--- | :--- |
| **show ip ospf neighbor** | Check if adjacencies are formed | State should be `FULL/DR` or `FULL/BDR` (not stuck in `INIT` or `2-WAY`). |
| **show ip ospf interface brief** | View OSPF-enabled interfaces & areas | Lists interfaces, their area, cost, and state. |
| **show ip route ospf** | Check OSPF routes in the routing table | Routes learned via OSPF will be marked with code `O`. |
| **show ip ospf database** | View the Link-State Database (LSDB) | Displays LSAs from all routers in the area. |
