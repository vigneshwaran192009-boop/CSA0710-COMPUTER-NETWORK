"""Task B2: compare star and hierarchical campus topology resources.
This script is a planning aid; it does not replace a Cisco Packet Tracer .pkt simulation.
"""
devices = 6
star_links = devices
full_mesh_links = devices * (devices - 1) // 2
print(f"Star topology links for {devices} endpoints: {star_links}")
print(f"Full-mesh links for {devices} endpoints: {full_mesh_links}")
print("Star failure observation: one endpoint cable failure isolates that endpoint.")
print("Central switch failure: all endpoints attached to that switch lose connectivity.")
print("Tree design: scalable across buildings; protect aggregation and backbone links with redundancy.")
print("Packet Tracer evidence still required: labelled .pkt file, addressing, ping/PDU and failure tests.")
