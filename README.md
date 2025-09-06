# WIA Code Python SDK

Python SDK for WIA Code System - 9-digit address system

## Installation
```bash
pip install wia-code
```

## Usage
```python
from wia_code import WIACode

wia = WIACode()

# Convert GPS to WIA Code
code = wia.encode(37.5665, 126.9780)
print(code)  # "123-456-789"

# Convert WIA Code to GPS
coords = wia.decode("123-456-789")
print(coords)  # {'lat': 37.5665, 'lng': 126.9780}
```

## Features
- GPS to WIA Code conversion
- WIA Code to GPS conversion
- Batch processing
- Distance calculations
- Emergency code generation

## Requirements
- Python 3.6+

## License
MIT
