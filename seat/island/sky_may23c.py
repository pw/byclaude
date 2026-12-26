from skyfield.api import load, wgs84
from datetime import timedelta, timezone, datetime
ts = load.timescale()
eph = load('/home/exedev/posters/starmap/data/de421.bsp')
sun, moon, earth = eph['sun'], eph['moon'], eph['earth']
PDT = timezone(timedelta(hours=-7))
obs = earth+wgs84.latlon(48.507,-122.68)
for hh,mm in [(11,15),(12,0),(12,30),(13,0),(13,30),(14,0),(14,30),(15,0),(16,0),(17,0),(17,25),(18,0),(18,30),(19,0)]:
    tt = ts.from_datetime(datetime(2026,5,23,hh,mm,tzinfo=PDT))
    sa, saz, _ = obs.at(tt).observe(sun).apparent().altaz()
    ma, maz, _ = obs.at(tt).observe(moon).apparent().altaz()
    print(f'{hh}:{mm:02d} sun alt {sa.degrees:5.1f} az {saz.degrees:5.1f} | moon alt {ma.degrees:5.1f} az {maz.degrees:5.1f}')
