"""Task B3: generate a blank, repeatable measurement matrix.
Enter real results from approved tests; no measured values are fabricated here.
"""
conditions = [
    ("Wired Ethernet", "Near switch", "Record speed/duplex"),
    ("Wi-Fi", "Near access point", "Record band and signal strength"),
    ("Wi-Fi", "Far from access point", "Record band and signal strength"),
]
print("Link, location, condition, RTT(ms), packet loss(%), TCP Mbps, notes")
for link, location, note in conditions:
    print(f"{link}, {location}, {note}, NOT MEASURED, NOT MEASURED, NOT MEASURED, enter actual result")
print("Controlled impairment combinations to test in an isolated approved environment:")
for delay in (20, 80, 150):
    for loss in (0, 1, 3):
        print(f"delay={delay} ms, packet_loss={loss}%")
print("Do not change production network settings without instructor approval.")
