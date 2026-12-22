from skyfield.api import load, wgs84
from skyfield import almanac
from datetime import timedelta, timezone, datetime
ts = load.timescale()
eph = load('/home/exedev/posters/starmap/data/de421.bsp')
sun, moon, earth = eph['sun'], eph['moon'], eph['earth']
PDT = timezone(timedelta(hours=-7))
for name,(lat,lon) in {'tillicum':(48.58,-123.0),'rosario':(48.52,-122.75),'anacortes':(48.507,-122.68)}.items():
    place = wgs84.latlon(lat,lon); obs = earth+place
    print(name)
    for hh,mm in [(5,30),(6,0),(7,0),(7,20),(7,45),(8,10),(8,30),(8,50),(9,15),(12,0),(13,0)]:
        tt = ts.from_datetime(datetime(2026,5,23,hh,mm,tzinfo=PDT))
        sa, saz, _ = obs.at(tt).observe(sun).apparent().altaz()
        ma, maz, _ = obs.at(tt).observe(moon).apparent().altaz()
        print(f'  {hh}:{mm:02d} sun alt {sa.degrees:5.1f} az {saz.degrees:5.1f} | moon alt {ma.degrees:5.1f} az {maz.degrees:5.1f}')
t0=ts.utc(2026,5,20); t1=ts.utc(2026,5,27)
t,y=almanac.find_discrete(t0,t1,almanac.moon_phases(eph))
for ti,yi in zip(t,y): print(almanac.MOON_PHASES[yi], ti.astimezone(PDT))
