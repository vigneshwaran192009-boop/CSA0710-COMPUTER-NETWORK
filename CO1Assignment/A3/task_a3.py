"""A3: Ethernet payload transmission time."""
payload=1500
rate=1_000_000_000
print(f"Ideal time: {payload*8/rate*1_000_000:.2f} microseconds")
print("70 m lab: Cat 6 UTP; 500 m backbone: fibre; temporary event: Wi-Fi.")
