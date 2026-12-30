samples=[4.2,5.1,4.8,None,6.0,5.4,4.9,None,5.2,4.4]
received=[x for x in samples if x is not None]
loss=100*(len(samples)-len(received))/len(samples)
avg=sum(received)/len(received) if received else 0
print(f'packet loss {loss:.1f} %')
print(f'average RTT {avg:.2f} ms')
print('Replace sample data with your actual ping output in the report.')
