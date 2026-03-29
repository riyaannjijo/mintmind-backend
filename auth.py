import random
import hashlib
from datetime import datetime, timedelta

def generate_otp():
    return str(random.randint(100000, 999999))

def hash_value(value):
    return hashlib.sha256(value.encode()).hexdigest()