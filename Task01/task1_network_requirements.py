"""Task 1 - Network requirements and link capacity."""

total_systems = 40
active_percentage = 70
traffic_per_system_mbps = 3
target_utilisation = 70
uplink_capacity_mbps = 100

active_systems = total_systems * active_percentage // 100
aggregate_traffic_mbps = active_systems * traffic_per_system_mbps
minimum_capacity_mbps = aggregate_traffic_mbps / (target_utilisation / 100)
available_bandwidth_per_system = uplink_capacity_mbps / active_systems

print("Active systems:", active_systems)
print("Aggregate offered traffic:", aggregate_traffic_mbps, "Mbps")
print("Minimum link capacity:", f"{minimum_capacity_mbps:.2f}", "Mbps")
print("100 Mbps uplink adequate?:", uplink_capacity_mbps * target_utilisation / 100 >= aggregate_traffic_mbps)
print("Equal bandwidth per active system on shared 100 Mbps link:",
      f"{available_bandwidth_per_system:.2f}", "Mbps")

print("Recommended uplink: 1 Gbps switched Ethernet")
