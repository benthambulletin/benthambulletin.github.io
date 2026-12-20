# Says how old the newest hourly reading in live.json is. Reads only; changes nothing.
# usage: python3 age.py PATH/TO/live.json
# alert=yes in the first three hours after the readings are three hours late, and again once each day after that.
import datetime, json, sys, time
try:
    import zoneinfo
    Z = zoneinfo.ZoneInfo('America/New_York')
except Exception:
    Z = datetime.timezone(datetime.timedelta(hours=-5))
t = json.load(open(sys.argv[1], encoding='utf-8'))['updated'] / 1000
age = (time.time() - t) / 3600
d = datetime.datetime.fromtimestamp(t, Z)
print('age_hours=%.1f' % age)
print('last_reading=%s %d:%02d %s' % (d.strftime('%a'), (d.hour + 11) % 12 + 1, d.minute, 'am' if d.hour < 12 else 'pm'))
print('alert=%s' % ('yes' if age >= 3 and (age - 3) % 24 < 3 else 'no'))
