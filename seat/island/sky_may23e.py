from skyfield.api import load, wgs84
from datetime import timedelta, timezone, datetime
ts = load.timescale()
eph = load('/home/exedev/posters/starmap/data/de421.bsp')
sun, moon, earth = eph['sun'], eph['moon'], eph['earth']
PDT = timezone(timedelta(hours=-7))
obs = earth+wgs84.latlon(48.55,-122.95)
for dd,hh,mm in [(23,18,55),(23,19,15),(23,19,45),(23,20,15),(23,20,50),(23,21,30),(23,22,30),(23,23,30),(24,0,30),(24,1,30),(24,2,0),(24,2,30),(24,3,0),(24,4,0),(24,5,0),(24,5,20)]:
    tt = ts.from_datetime(datetime(2026,5,dd,hh,mm,tzinfo=PDT))
    sa, saz, _ = obs.at(tt).observe(sun).apparent().altaz()
    ma, maz, _ = obs.at(tt).observe(moon).apparent().altaz()
    print(f"{dd} {hh}:{mm:02d} sun alt {sa.degrees:5.1f} az {saz.degrees:5.1f} | moon alt {ma.degrees:5.1f} az {maz.degrees:5.1f}")
