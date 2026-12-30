# COMPUTER NETWORKS – ASSIGNMENT 1 (CO1)
## Physical Layer & Communication Basics

**Name:** Vigneshwaran R  
**Register Number:** 1911260109  
**Course Outcome:** CO1

## A1 – Network components and communication requirements

### A1.1 Components
End devices include desktops, laptops, printers, servers and IoT sensors. Intermediary devices include switches, routers/Layer-3 switches and wireless access points. A NIC connects a device to the network and provides a MAC address. Transmission media carry signals. Network software includes drivers, operating-system network services, TCP/IP protocols and client/server applications.

When a student requests a file, the application creates a request. The OS protocol stack encapsulates it, the NIC sends frames through the access switch, routers forward packets to the server network, and the server responds. Use Cat 6 UTP from lab PCs to managed access switches, fibre uplinks to distribution/core switches and managed APs for wireless users.

### A1.2 Network categories and connections
PAN connects personal devices; LAN connects a room/building/campus; MAN spans a city; WAN spans large geographical areas. The university-owned network is mainly a campus LAN, connected to external MAN/WAN services through a provider. Point-to-point connects two endpoints; multipoint shares a link among several endpoints.

Recommended access: wired Ethernet in laboratories for stable bandwidth; wired links for fixed library PCs plus Wi-Fi for mobile users; managed Wi-Fi with wired backhaul in hostels for mobility and density.

### A1.3 Capacity
Active systems = 40 × 70% = 28. Offered traffic = 28 × 3 = 84 Mbps. Required capacity at 70% utilisation = 84 / 0.70 = 120 Mbps. A 100 Mbps uplink supports only 70 Mbps at the target utilisation and is inadequate. Recommend 1 Gbps switched Ethernet.

Alternative shared hub: ideal equal share = 100 / 28 = 3.57 Mbps per active system. A hub shares bandwidth and collision domain; simultaneous transmissions contend. A switched full-duplex LAN gives each device a dedicated port and avoids shared Ethernet collisions.

## A2 – Network model, topology and standards

### A2.1 Topologies
Bus: backbone failure may affect the whole segment. Star: one endpoint cable affects one device; central switch failure affects attached devices. Ring: a break may interrupt the ring unless protected. Mesh: multiple paths improve resilience but increase cost and cabling. Tree: scalable, but an upper-level link failure can isolate a branch.

Recommend switched star inside laboratories and hierarchical/tree topology between buildings. Use redundant fibre uplinks and resilient core devices where budget permits.

### A2.2 OSI model: laptop to printer
1. Application – user network service, e.g. IPP printing.
2. Presentation – data representation, encoding and encryption.
3. Session – establishes and manages communication sessions.
4. Transport – end-to-end delivery using TCP/UDP; segments.
5. Network – logical addressing and routing using IP; packets.
6. Data Link – local delivery using MAC addresses and Ethernet; frames.
7. Physical – sends bits as electrical, optical or radio signals.

Encapsulation adds control information as data moves down the sender stack. Decapsulation removes it in reverse order at the receiver. Ethernet framing is Layer 2; physical signalling is Layer 1.

### A2.3 Protocols and standards
A protocol defines communication rules; a standard is an agreed specification that supports interoperability. ISO develops international standards and the OSI model; IEEE develops Ethernet 802.3 and Wi-Fi 802.11; IETF develops Internet protocols and RFCs. OSI has seven layers. TCP/IP is commonly represented as application, transport, internet and network access. TCP/IP application maps to OSI Layers 5–7; transport to Layer 4; internet to Layer 3; network access to Layers 1–2. Standards let products from different vendors interoperate.

Alternative troubleshooting: TCP/IP uses fewer groups, while OSI gives a detailed layer checklist. Examples: unplugged cable (physical), incorrect route (network), stopped file service (application).

## A3 – Transmission media, Ethernet and 5G

### A3.1 Media selection
Use Cat 6 UTP for the 70 m laboratory link; optical fibre for the 500 m building backbone; Wi-Fi for the temporary outdoor event. UTP is economical but has distance and EMI limits. Fibre supports longer reach, high capacity and electrical isolation. Coaxial cable is used in some broadband/RF systems but is not the preferred modern campus LAN access medium. Wireless offers mobility and fast deployment but is affected by interference, attenuation and shared-medium contention.

### A3.2 Ethernet frame and timing
MAC addresses identify interfaces at Layer 2. Ethernet includes destination/source MAC, EtherType/length, payload and frame check sequence (FCS). Preamble and start-frame delimiter support synchronisation; FCS detects errors.

Ideal payload time = (1,500 bytes × 8) / 1,000,000,000 bps = 0.000012 s = 12 microseconds. Actual file-transfer goodput is lower because of framing, inter-frame gap, IP/TCP/UDP overhead, acknowledgements, retransmissions, host CPU/storage and link negotiation.

### A3.3 5G
eMBB provides enhanced mobile broadband; URLLC targets ultra-reliable low-latency communication; mMTC supports many connected devices. Campus uses include high-capacity mobile learning and connected monitoring sensors. 5G uses cellular radio access and managed mobility; Wi-Fi is a local wireless LAN. 5G does not replace Ethernet, IP, transport or application protocols. For a 500 m building connection, fibre is the primary backbone; 5G may complement it for mobility or backup, depending on coverage, spectrum, service and cost.

## A4 – Reliable campus network design

### A4.1 Layout
Connect lab PCs/printers to managed access switches using Cat 6 UTP. Connect APs to access switches. Aggregate access switches through building distribution switches. Connect building distribution to the campus core/data centre using fibre. Use a Layer-3 core/router for inter-VLAN routing and Internet access; connect servers to data-centre switches. Separate administration, labs, students, servers and management using VLANs. Add redundant core/backbone paths where possible.

### A4.2 IPv4
192.168.10.25/24 belongs to 192.168.10.0/24. 192.168.20.50/24 belongs to 192.168.20.0/24. They are different subnets and need a router or Layer-3 switch to communicate. The subnet mask identifies network/host portions; the default gateway forwards to remote networks; DNS translates names to IP addresses. Gateway 192.168.20.1 is wrong for the PC because it is outside 192.168.10.0/24. A local gateway such as 192.168.10.1 is appropriate if that is the router interface. DHCP suits most user computers; use static addresses or reservations for servers, printers and infrastructure.

## A5 – Design evaluation

### A5.1 Copper vs fibre
A standard twisted-pair Ethernet channel is typically limited to 100 m. Do not assume ordinary 1 Gbps copper Ethernet supports 500 m. Fibre is more suitable for 500 m, offering reach, capacity, EMI immunity and electrical isolation. Check Ethernet PHY, fibre type, wavelength, transceiver compatibility, connectors, optical budget, switch ports and installation certification.

### A5.2 Recommendation
Use switched star access and hierarchical/tree campus topology; fibre building backbone, 10 Gbps where justified; Cat 6 UTP for fixed endpoints within channel limits; managed Wi-Fi APs placed using coverage/capacity surveys; 5G as a complementary mobility or backup option. Priorities: (1) investigate/repair inter-building loss using link status and error counters; (2) improve crowded Wi-Fi using coverage/channel/client-load measurements; (3) upgrade congested uplinks using utilisation/throughput measurements. Wireless bridges should be approved only after line-of-sight, interference, signal, throughput, latency and weather testing.

## B1 – Real network inspection and measurement

### B1.1 Interface
Windows: run ipconfig /all and Get-NetAdapter. Linux: run ip addr and ip route. Record IPv4, mask/prefix, gateway, DNS, MAC, wired/wireless type, link speed and duplex where available. Paste actual command output before submission.

### B1.2 Delay/path
Run ping with 30 packets and tracert/traceroute to one local destination, one destination in another Indian city and one overseas destination at two times. Record minimum/average/maximum RTT and loss. RTT includes propagation, transmission, processing and queuing in both directions. Traceroute hops may not reply because of filtering or rate limits.

### B1.3 Throughput
If an approved second computer/test endpoint is available, run iperf3 -s on server; on client run iperf3 -c SERVER -t 20 and iperf3 -c SERVER -t 20 -P 4. UDP example: iperf3 -c SERVER -u -b 20M -t 20. Record throughput, jitter and loss; compare wired and Wi-Fi if available. Do not claim unperformed tests.

### B1.4 Results
Compare actual interface speed, RTT, loss and throughput against application targets. The provided sample code gives 20% packet loss and 5.00 ms average RTT. Replacing one missing sample with 5.0 ms changes loss to 10%; average RTT uses received replies only. Actual interface and network measurements must be added by the student.

## B2 – Topology and media simulation
Build a star lab LAN and a hierarchical multi-building model in Cisco Packet Tracer. Include PCs, switches, router/Layer-3 gateway and servers. Configure IP/mask/gateway, verify ping and simulation PDUs, then test endpoint cable and central/backbone failures. Compare copper access with fibre backbone. Attach the actual .pkt file, labelled screenshots, addressing table, ping/PDU output and failure observations. Simulator results are not field measurements.

## B3 – Media and Ethernet performance
Measure wired and Wi-Fi RTT/iperf3 throughput. For Wi-Fi record band, signal strength and distance, then repeat near/far from AP. Record negotiated Ethernet speed/duplex; compare 100 Mbps and 1 Gbps in a simulator or approved lab. In an isolated approved environment test delays 20/80/150 ms with loss 0/1/3 percent, recording RTT, loss and TCP throughput. Higher delay raises RTT; loss can reduce TCP throughput due to retransmissions/congestion control.

Medium choices: UTP for fixed lab endpoints; fibre for building backbone; Wi-Fi for temporary/mobile spaces. Compare bandwidth, distance, interference, reliability, mobility and cost. A private 5G network requires spectrum, coverage, compatible devices and investment. Clearly label measured, simulated and researched values. Add actual measurements before submission.

## B4 – Final engineering decision

### B4.1 Expansion
Active computers = 60 × 70% = 42. Offered traffic = 42 × 3 Mbps = 126 Mbps. Required capacity at 70% utilisation = 126 / 0.70 = 180 Mbps. Recommend a 1 Gbps uplink, considering total campus demand and oversubscription.

### B4.2 Validation
Test host-to-gateway connectivity, inter-subnet connectivity/addressing and one selected link/device failure/recovery in Packet Tracer. Record method, expected result and observed result. Add actual outputs and limitations.

### B4.3 Final architecture
Use hierarchical switching, fibre backbone, Cat 6 access, managed Wi-Fi and Layer-3 core. Configure compatible speed/duplex and monitor utilisation, errors, coverage and loss. Prioritise repairs using measured faults/congestion; plan redundant fibre and scalable switch capacity. Use 5G only where mobility or backup needs justify cost.

## Final checklist
- Add real B1 interface, ping, traceroute and iperf3 outputs.
- Add B2 Packet Tracer .pkt file and screenshots.
- Add real B3 wired/Wi-Fi and impairment measurements.
- Fill OS and software versions in README.
- Run all Python programs and share repository with faculty.
