"""Task 2 - Network topology link-count comparison."""

devices = 6

star_links = devices
full_mesh_links = devices * (devices - 1) // 2

print("Number of end devices:", devices)
print("Star links:", star_links)
print("Full-mesh links:", full_mesh_links)
print("Extra links required by full mesh:", full_mesh_links - star_links)

print("\nRecommended campus design:")
print("- Star topology for laboratory access networks.")
print("- Hierarchical/tree topology for connecting campus buildings.")
