"""A1: network requirements and link capacity."""
active = 40 * 0.70
offered = active * 3
required = offered / 0.70
print(f"Active systems: {active:.0f}")
print(f"Offered traffic: {offered:.0f} Mbps")
print(f"Minimum capacity: {required:.0f} Mbps")
print(f"100 Mbps adequate at 70% target: {100*0.70 >= offered}")
print(f"Equal share on 100 Mbps hub: {100/active:.2f} Mbps")
print("Recommendation: 1 Gbps switched Ethernet.")
