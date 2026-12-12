from skyfield.api import load, wgs84
from skyfield import almanac
from datetime import timedelta, timezone, datetime
ts = load.timescale()
eph = load('/home/exedev/posters/starmap/data/de421.bsp')
sun, moon, earth = eph['sun'], eph['moon'], eph['earth']
place = wgs84.latlon(48.50, -122.95)
obs = earth + place
PDT = timezone(timedelta(hours=-7))
for day in (21,):
    t0 = ts.utc(2026, 5, day, 7); t1 = ts.utc(2026, 5, day+1, 7)
    f = almanac.sunrise_sunset(eph, place)
    t, y = almanac.find_discrete(t0, t1, f)
    for ti, yi in zip(t, y):
        print(day, 'sunrise' if yi else 'sunset', ti.astimezone(PDT).strftime('%H:%M'))
    for hh, mm in [(18,30),(19,10),(19,30),(20,0),(20,30),(20,48),(21,0),(21,15),(21,30),(21,45),(22,0),(22,30)]:
        tt = ts.from_datetime(datetime(2026,5,day,hh,mm,tzinfo=PDT))
        sa, saz, _ = obs.at(tt).observe(sun).apparent().altaz()
        ma, maz, _ = obs.at(tt).observe(moon).apparent().altaz()
        ill = almanac.fraction_illuminated(eph, 'moon', tt)
        print(f'  {hh}:{mm:02d} sun alt {sa.degrees:5.1f} az {saz.degrees:5.1f} | moon alt {ma.degrees:5.1f} az {maz.degrees:5.1f} illum {ill*100:4.1f}%')
