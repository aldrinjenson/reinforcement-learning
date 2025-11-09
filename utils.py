from datetime import datetime
import pytz

def get_est_time_str():
    est = pytz.timezone('US/Eastern')
    return datetime.now(est).strftime('%Y-%m-%d %I:%M:%S %p %Z')
