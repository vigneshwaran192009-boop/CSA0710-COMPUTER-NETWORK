"""Task B4: calculate the expanded laboratory uplink requirement."""
computers = 60
active_ratio = 0.70
traffic_per_active_mbps = 3
target_utilisation = 0.70
active = computers * active_ratio
offered = active * traffic_per_active_mbps
required = offered / target_utilisation
print(f"Active computers: {active:.0f}")
print(f"Offered traffic: {offered:.0f} Mbps")
print(f"Minimum capacity at 70% utilisation: {required:.0f} Mbps")
print("Recommendation: 1 Gbps uplink, while checking aggregate campus demand and oversubscription.")
