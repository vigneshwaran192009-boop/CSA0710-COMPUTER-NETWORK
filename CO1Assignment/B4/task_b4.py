active=60*0.70
traffic=active*3
capacity=traffic/0.70
print(f'Active computers: {active:.0f}')
print(f'Offered traffic: {traffic:.0f} Mbps')
print(f'Minimum capacity: {capacity:.0f} Mbps')
print('Recommendation: 1 Gbps uplink with fibre campus backbone.')
