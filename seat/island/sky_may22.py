from skyfield.api import load, wgs84
from skyfield import almanac
from datetime import timedelta, timezone, datetime
ts = load.timescale()
eph = load('/home/exedev/posters/starmap/data/de421.bsp')
sun, moon, earth = eph['sun'], eph['moon'], eph['earth']
place = wgs84.latlon(48.50, -122.95)
obs = earth + place
PDT = timezone(timedelta(hours=-7))
for day in (21,22):
    t0 = ts.utc(2026, 5, day, 7); t1 = ts.utc(2026, 5, day+1, 7)
    for name, f in (('sun', almanac.sunrise_sunset(eph, place)), ('moon', almanac.risings_and_settings(eph, moon, place))):
        t, y = almanac.find_discrete(t0, t1, f)
        for ti, yi in zip(t, y):
            print(day, name, 'rise' if yi else 'set', ti.astimezone(PDT).strftime('%H:%M'))
for day, hh, mm in [(21,21,30),(21,22,0),(21,23,0),(22,0,0),(22,1,0),(22,1,30),(22,2,0),(22,4,30),(22,5,0),(22,5,25),(22,6,0),(22,7,0),(22,8,0),(22,9,30),(22,10,0),(22,14,0),(22,20,0),(22,21,0)]:
    tt = ts.from_datetime(datetime(2026,5,day,hh,mm,tzinfo=PDT))
    sa, saz, _ = obs.at(tt).observe(sun).apparent().altaz()
    ma, maz, _ = obs.at(tt).observe(moon).apparent().altaz()
    ill = almanac.fraction_illuminated(eph, 'moon', tt)
    print(f'  {day} {hh}:{mm:02d} sun alt {sa.degrees:5.1f} az {saz.degrees:5.1f} | moon alt {ma.degrees:5.1f} az {maz.degrees:5.1f} illum {ill*100:4.1f}%')
