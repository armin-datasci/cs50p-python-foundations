import sys
import requests

if len(sys.argv) >= 2:
    try:
        n = float(sys.argv[1])
    except ValueError:
        print("Command-line argument is not a number")
        sys.exit()
else:
    print('Missing command-line argument')
    sys.exit()

# YourApiKey must be replaced with your real API key
# api = 'https://rest.coincap.io/v3/assets/bitcoin?apiKey=YourApiKey'
# API key = 29d9df963c541670f5602d265841138c7363f46bb403ae619286821ce6f64257
# api = 'https://rest.coincap.io/v3/assets/bitcoin?apiKey=9d9df963c541670f5602d265841138c7363f46bb403ae619286821ce6f64257'
# response = requests.get(api)
# print(response.json())

data = {	
    'id': "bitcoin",
    'rank': 1,
    'symbol': "BTC",
    'name': "Bitcoin",
    'supply': 19948012.000000000000000000,
    'maxSupply': 21000000.000000000000000000,
    'marketCapUsd': 2012267180606.900146484375000000,
    'volumeUsd24Hr': 56201992108.032173156738281250,
    'priceUsd': 100875.575000000011641532,
    'changePercent24Hr': -1.0732813572619284,
    'vwap24Hr': 102327.43008368161,
    'explorer': "https://blockchain.info/",
    'timestamp': 1763050903668,
    'tokens': ''
    }

print(f"${n * data['priceUsd']:,.4f}")