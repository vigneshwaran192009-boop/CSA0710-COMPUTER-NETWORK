"""Task B1: summarise ping samples and calculate packet loss."""
RTT_MS = [4.2, 5.1, 4.8, None, 6.0, 5.4, 4.9, None, 5.2, 4.4]

def summarise(samples):
    if not samples:
        return 0.0, 0.0
    received = [x for x in samples if x is not None]
    loss = 100 * (len(samples) - len(received)) / len(samples)
    average = sum(received) / len(received) if received else 0.0
    return loss, average

loss, avg = summarise(RTT_MS)
print(f"packet loss {loss:.1f} %")
print(f"average RTT {avg:.2f} ms")

changed = RTT_MS.copy()
changed[3] = 5.0
loss2, avg2 = summarise(changed)
print("After replacing one lost sample with 5.0 ms:")
print(f"packet loss {loss2:.1f} %")
print(f"average RTT {avg2:.2f} ms")
