import hashlib
from pathlib import Path
from urllib.request import urlopen
import pandas as pd


def source():
    path = Path('input.csv')
    data = path.read_bytes() if path.exists() else urlopen(
        'https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/AER/NMES1988.csv',
        timeout=30).read()
    if hashlib.sha256(data).hexdigest() != 'cbaf6eb0ae09f36ef6ff64efe6e31c1e2e18e2c0b95d5813a9ebb63ded19fd3f':
        raise ValueError('Source snapshot changed. Review the schema before refreshing.')
    path.write_bytes(data)
    return pd.read_csv(path)
