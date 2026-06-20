import datetime, pytz

def get_date_delta(date, time, delta, jump):
  dtlist = [int(n) for n in date.split('-') + time.split(':')]
  d = datetime.datetime(*dtlist)
  d += datetime.timedelta(hours=jump * delta)

  timezone = pytz.timezone('America/Chicago')
  return timezone.localize(d)

def get_timestamp():
  return datetime.datetime.now().strftime('%s')

def from_timestamp(timestamp):
  timestamp = datetime.datetime.strptime(timestamp, '%Y-%m-%dT%H:%M:%S.%fZ')
  return pytz.utc.localize(timestamp)

def to_timestamp(d):
  return d.strftime('%Y-%m-%dT%H:%M:%S%z')
