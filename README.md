# WIA Pin Code Python SDK
Python SDK for WIA Pin Code System - 9-digit address system

## Installation
pip install wia-pincode
Usage
pythonfrom wia_pincode import WIAPinCode

wia = WIAPinCode()

# Convert GPS to WIA Pin Code
code = wia.encode(37.5665, 126.9780)
print(code)  # "123-456-789"

# Convert WIA Pin Code to GPS
coords = wia.decode("123-456-789")
print(coords)  # {'lat': 37.5665, 'lng': 126.9780}
Features

GPS to WIA Pin Code conversion
WIA Pin Code to GPS conversion
Batch processing
Distance calculations
Emergency code generation

Requirements

Python 3.6+

License
MIT
