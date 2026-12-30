active=60*0.70
traffic=active*3
required=traffic/0.70
print(f'Active systems: {active:.0f}')
print(f'Offered traffic: {traffic:.0f} Mbps')
print(f'Minimum capacity: {required:.0f} Mbps')
print('Recommendation: 1 Gbps uplink and fibre for 500 m backbone.')
