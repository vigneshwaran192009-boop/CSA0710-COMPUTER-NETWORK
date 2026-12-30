"""B3: test matrix reminder; enter actual measurements."""
for link,place in [("Ethernet","near switch"),("Wi-Fi","near AP"),("Wi-Fi","far from AP")]:
    print(f"{link} | {place} | RTT: enter | Loss: enter | TCP Mbps: enter")
for delay in (20,80,150):
    for loss in (0,1,3):
        print(f"Test delay={delay}ms loss={loss}% in approved isolated lab")
