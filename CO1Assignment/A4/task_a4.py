"""A4: IPv4 subnet comparison."""
import ipaddress
def same_subnet(a,p,b,q):
    return ipaddress.ip_network(f"{a}/{p}",strict=False)==ipaddress.ip_network(f"{b}/{q}",strict=False)
for x in [("192.168.10.25",24,"192.168.10.50",24),("192.168.10.25",24,"192.168.20.50",24),("10.1.4.8",16,"10.1.9.2",16),("192.168.10.25",24,"192.168.11.50",24)]:
    print(same_subnet(*x))
