"""Task A3: transmission media, Ethernet timing and 5G analysis."""
payload_bytes = 1500
link_bps = 1_000_000_000
time_seconds = payload_bytes * 8 / link_bps
print(f"Ideal payload transmission time: {time_seconds * 1_000_000:.2f} microseconds")

choices = {
    "Laboratory (70 m)": "Cat 5e/Cat 6 UTP Ethernet",
    "Building backbone (500 m)": "Optical fibre",
    "Temporary outdoor event": "Wi-Fi / suitable wireless link",
}
for place, medium in choices.items():
    print(f"{place}: {medium}")

print("5G capabilities: eMBB, URLLC and mMTC")
print("Campus uses: high-capacity mobile learning and connected monitoring sensors")
print("Recommendation: fibre is the primary 500 m backbone; 5G can complement it.")
