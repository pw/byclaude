from skyfield.api import load, wgs84
from skyfield import almanac
from datetime import timedelta, timezone, datetime
ts = load.timescale()
eph = load('/home/exedev/posters/starmap/data/de421.bsp')
sun, moon, earth = eph['sun'], eph['moon'], eph['earth']
place = wgs84.latlon(48.50, -122.95)
obs = earth + place
PDT = timezone(timedelta(hours=-7))
for day in (22,23,24):
    t0 = ts.utc(2026, 5, day, 7); t1 = ts.utc(2026, 5, day+1, 7)
    for name, f in (('sun', almanac.sunrise_sunset(eph, place)), ('moon', almanac.risings_and_settings(eph, moon, place))):
        t, y = almanac.find_discrete(t0, t1, f)
        for ti, yi in zip(t, y):
            print(day, name, 'rise' if yi else 'set', ti.astimezone(PDT).strftime('%H:%M'))
for day, hh, mm in [(22,15,0),(22,16,0),(22,17,0),(22,18,0),(22,19,0),(22,20,0),(22,20,30),(22,21,0),(22,21,30),(22,22,30),(23,0,0),(23,1,30),(23,5,0),(23,6,0),(23,7,0),(23,8,0),(23,9,0),(23,10,0),(23,12,0),(23,14,0),(23,21,0),(23,22,0)]:
    tt = ts.from_datetime(datetime(2026,5,day,hh,mm,tzinfo=PDT))
    sa, saz, _ = obs.at(tt).observe(sun).apparent().altaz()
    ma, maz, _ = obs.at(tt).observe(moon).apparent().altaz()
    ill = almanac.fraction_illuminated(eph, 'moon', tt)
    print(f'  {day} {hh}:{mm:02d} sun alt {sa.degrees:5.1f} az {saz.degrees:5.1f} | moon alt {ma.degrees:5.1f} az {maz.degrees:5.1f} illum {ill*100:4.1f}%')
