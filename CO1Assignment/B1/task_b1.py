"""B1: ping sample summary; replace with actual measurements for submission."""
samples=[4.2,5.1,4.8,None,6.0,5.4,4.9,None,5.2,4.4]
received=[v for v in samples if v is not None]
loss=100*(len(samples)-len(received))/len(samples)
avg=sum(received)/len(received) if received else 0
print(f"packet loss {loss:.1f} %")
print(f"average RTT {avg:.2f} ms")
print("Add actual ipconfig/ip addr, ping, traceroute and iperf3 outputs to report.")
