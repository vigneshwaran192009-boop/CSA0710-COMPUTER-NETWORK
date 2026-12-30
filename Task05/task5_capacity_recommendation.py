"""Task A5: evaluate backbone options and print a recommendation."""
copper_distance_m = 500
fibre_distance_m = 500
print(f"Copper route: {copper_distance_m} m; standard twisted-pair Ethernet channel reach is typically up to 100 m.")
print(f"Fibre route: {fibre_distance_m} m; select a compatible fibre Ethernet PHY and transceivers.")
print("Primary recommendation: 10 Gbps optical-fibre backbone, subject to equipment and optical-budget checks.")
print("Check fibre type, wavelength, connectors, transceiver compatibility, switch ports and installation certification.")
print("Priorities: repair inter-building links; improve Wi-Fi coverage/capacity; upgrade congested uplinks.")
