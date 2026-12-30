# Computer Networks – Assignment 1 (CO1)
**Name:** Vigneshwaran R  
**Register Number:** 1911260109  
**Topic:** Physical Layer & Communication Basics

## PART A – DESIGN

### A1. Understand the Network and Communication Requirements

**A1.1 Network components**
- End devices: desktop computers, laptops, printers, servers and IoT devices.
- Intermediary devices: switches, routers and wireless access points.
- NIC: connects a device to the network and provides a MAC address.
- Transmission media: copper, fibre or wireless links carry data.
- Network software: operating-system network stack, drivers, protocols and client/server applications.
When a student opens a campus file, the application creates a request. The network stack encapsulates it, the NIC sends frames through switches and routers, and the server receives the request and returns the file. A laboratory should use access switches connected to the campus distribution/core through fibre uplinks.

**A1.2 Network classification and connections**
The campus network is mainly a LAN. PAN covers personal devices; MAN connects networks across a city; WAN covers large geographical areas. A point-to-point link connects two endpoints, while a multipoint link is shared by several endpoints. Use wired Ethernet for laboratory desktops and servers because it is stable and provides predictable bandwidth. Use Wi-Fi in libraries and hostels for mobility. Use fibre for inter-building links.

**A1.3 Link capacity**
Active systems = 40 × 0.70 = 28.  
Offered traffic = 28 × 3 Mbps = **84 Mbps**.  
A 100 Mbps link at 70% utilisation provides 70 Mbps, so it is inadequate.  
Minimum capacity = 84 / 0.70 = **120 Mbps**.  
Recommend a **1 Gbps switched Ethernet uplink** for practical headroom. A shared 100 Mbps segment gives 100 / 28 = **3.57 Mbps per active system** under ideal equal sharing. A switched full-duplex LAN provides dedicated access links and avoids classic shared Ethernet collisions.

### A2. Network Models, Topologies and Standards

**A2.1 Topologies**
- Bus: shared backbone; backbone failure can affect all devices and contention increases.
- Star: each device connects to a central switch; one access-cable failure affects one device, but central-switch failure affects the star.
- Ring: devices form a loop; a break can interrupt a basic ring.
- Mesh: multiple paths improve resilience but require more links and cost.
- Tree: hierarchical and scalable; critical aggregation links need redundancy.
Use star topology inside laboratories and a hierarchical tree with redundant fibre paths between campus buildings.

**A2.2 OSI model**
1. Application – user network services, such as printing.
2. Presentation – data format, translation and encryption where used.
3. Session – manages communication sessions.
4. Transport – TCP/UDP delivery and segmentation.
5. Network – IP addressing and routing.
6. Data Link – Ethernet frames and MAC addresses.
7. Physical – transmits bits as electrical, optical or radio signals.
Encapsulation adds control information at the sender. Decapsulation removes it at the receiver. Ethernet framing is at the Data Link layer; physical signalling is at the Physical layer.

**A2.3 Protocols, standards and models**
A protocol defines communication rules and message formats. A standard is an agreed specification that promotes compatibility. ISO develops international standards and the OSI model; IEEE develops standards such as Ethernet (802.3) and Wi-Fi (802.11); IETF publishes Internet standards and RFCs such as IP and TCP. OSI has seven layers; TCP/IP is commonly represented by link, internet, transport and application layers. Standards allow equipment from different vendors to communicate. With TCP/IP troubleshooting, the same layered approach is used but with fewer layer groupings.

### A3. Transmission Media, Ethernet and 5G

**A3.1 Medium selection**
- 70 m laboratory: Cat 5e/Cat 6 UTP Ethernet, within the usual 100 m channel limit.
- 500 m building link: optical fibre for distance, high bandwidth and immunity to electromagnetic interference.
- Temporary outdoor event: Wi-Fi or a suitable point-to-point wireless link where cable installation is impractical.
Coaxial cable is mainly used in legacy or specialised RF systems rather than modern switched-LAN access.

**A3.2 Ethernet**
A MAC address identifies a Layer-2 interface. An Ethernet frame contains destination MAC, source MAC, EtherType/length, payload and frame check sequence. The preamble and start-frame delimiter support synchronisation. For a 1,500-byte payload on a 1 Gbps link:
Transmission time = (1,500 × 8) / 1,000,000,000 = **0.000012 seconds = 12 μs**.
Actual application throughput is lower due to frame and protocol overhead, inter-frame gap, TCP acknowledgements/congestion control, host/storage performance and link conditions. Full duplex supports simultaneous sending and receiving.

**A3.3 5G**
eMBB provides high data rates; URLLC targets very low latency and high reliability; mMTC supports many connected devices. Campus uses include high-capacity student access and connected sensors/remote monitoring. 5G uses cellular radio access and a mobile core; Wi-Fi is local wireless LAN access. 5G complements rather than replaces Ethernet, IP and transport/application protocols.

### A4. Reliable Campus Network Design

**A4.1 Logical and physical layout**
Use access switches for laboratory PCs, printers and access points. Connect building distribution/core switches through fibre. Place servers in the data centre. Use routers or Layer-3 switches for inter-subnet routing. Use copper Ethernet for fixed devices within buildings, fibre for building backbones and Wi-Fi for mobile users. Provide redundant uplinks or dual core paths where possible.

**A4.2 Addressing**
PC 192.168.10.25/24 belongs to 192.168.10.0/24. Printer 192.168.20.50/24 belongs to 192.168.20.0/24. They are in different subnets and need a router or Layer-3 switch to communicate. The subnet mask identifies the network portion; the default gateway forwards traffic to other networks; DNS resolves names to IP addresses. Gateway 192.168.20.1 is incorrect for the PC because it is outside 192.168.10.0/24. The completed Python program is in **Task04**.

**Static vs DHCP:** DHCP is suitable for user computers because it reduces manual work and configuration errors. Use static addresses or DHCP reservations for servers, routers, printers and infrastructure devices that need predictable addresses.

### A5. Design Evaluation and Recommendation

**A5.1 Copper vs fibre**
A standard twisted-pair Ethernet channel is generally limited to 100 m, so a 500 m copper run cannot be assumed to support 1 Gbps Ethernet. Fibre is preferred for 500 m because it supports longer distances, higher capacity, electrical isolation and immunity to EMI. Check the Ethernet PHY standard, fibre type, wavelength, transceiver compatibility, connectors, optical budget and switch-port support before procurement.

**A5.2 Final recommendation**
Use switched star access inside buildings and a hierarchical tree campus design. Use fibre for the inter-building backbone, Cat 6/6A copper for fixed endpoints within the supported distance, managed Wi-Fi for mobile users and 5G as a complementary mobility or backup option. Priorities: (1) repair/replace unreliable inter-building links, (2) improve congested Wi-Fi coverage and access-point placement, and (3) upgrade oversubscribed uplinks. A wireless bridge should be approved only after line-of-sight, interference, signal strength, throughput, latency, jitter and weather effects are measured.

## PART B – IMPLEMENTATION & EXPERIMENTAL INVESTIGATION

### B1. Real network inspection and measurement
Run `ipconfig /all` on Windows and record the IPv4 address, subnet mask, gateway, DNS and MAC address. Run `ping -n 30 <destination>` and `tracert <destination>` for three reachable destinations at two times of day. RTT includes propagation, transmission, processing and queuing delays. Traceroute hops may not reply because of ICMP filtering or rate limiting.

For throughput, if two authorised computers are available, run `iperf3 -s` on one and `iperf3 -c <server-IP> -t 20` on the other. Compare with `iperf3 -c <server-IP> -t 20 -P 4`. UDP testing can use `iperf3 -c <server-IP> -u -b <rate> -t 20`. Record actual outputs; do not substitute estimated values. The summarising Python program is in **TaskB1**.

**Evidence note:** Actual IP details, ping/traceroute results and iperf3 measurements must be collected on the student's own network. They are intentionally not invented in this report.

### B2. Topology and media simulation
In Cisco Packet Tracer, create a labelled star LAN and a hierarchical campus tree. Configure IP addresses and gateways, then test connectivity with ping or Simple PDU. Disconnect one endpoint cable and record that only the endpoint is affected. Disable the central switch and record the wider outage. For the tree, test a branch or backbone-link failure. Save the actual Packet Tracer file and screenshots/command outputs in TaskB2. A simulator does not reproduce a real fibre optical budget or detailed radio propagation.

### B3. Media and Ethernet performance
Compare wired Ethernet and Wi-Fi using ping and iperf3. Record near/far Wi-Fi location, frequency band and signal strength if available. Wired Ethernet is normally more stable; Wi-Fi varies with distance, obstacles, interference, contention and access-point load. Record negotiated speed and duplex at both ends. Test at least six delay/loss conditions using an approved lab setup and record RTT, packet loss and throughput. Increased delay raises RTT; packet loss generally reduces TCP throughput. Do not invent measurements: include the actual command outputs and identify whether results are measured or simulated.

### B4. Final engineering decision
For 60 computers: active = 60 × 0.70 = **42**. Offered traffic = 42 × 3 Mbps = **126 Mbps**. Required capacity at 70% utilisation = 126 / 0.70 = **180 Mbps**. Recommend a practical 1 Gbps uplink, while checking aggregate demand from other laboratories. Validate connectivity, addressing/default gateway and one failure scenario in Packet Tracer, and record expected and observed outcomes. The final architecture should use hierarchical switching, fibre backbone, copper access, managed Wi-Fi and 5G only where its mobility or backup role is justified.

---
**Submission reminder:** Add your own real-network outputs and Packet Tracer/Wireshark evidence before final faculty submission.
