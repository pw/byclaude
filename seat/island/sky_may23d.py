from skyfield.api import load, wgs84
from datetime import timedelta, timezone, datetime
ts = load.timescale()
eph = load('/home/exedev/posters/starmap/data/de421.bsp')
sun, moon, earth = eph['sun'], eph['moon'], eph['earth']
PDT = timezone(timedelta(hours=-7))
obs = earth+wgs84.latlon(48.55,-122.95)
for hh,mm in [(16,30),(17,0),(17,25),(17,45),(18,15),(18,45),(18,55),(19,15),(19,45),(20,15),(20,50),(21,15),(21,45)]:
    tt = ts.from_datetime(datetime(2026,5,23,hh,mm,tzinfo=PDT))
    sa, saz, _ = obs.at(tt).observe(sun).apparent().altaz()
    ma, maz, _ = obs.at(tt).observe(moon).apparent().altaz()
    print(f'{hh}:{mm:02d} sun alt {sa.degrees:5.1f} az {saz.degrees:5.1f} | moon alt {ma.degrees:5.1f} az {maz.degrees:5.1f}')
