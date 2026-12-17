"""Rebuild the two marine layers from the independent DANS reconstruction.
Run python code/rebuild_sea.py /path/to/ships-before-steam/data /empty/output
The passage IDs preserve the 90 editorial selections in the published map.
See 02m_sea.py for the original land mask, route ranking and selection method.
"""
import json,sys
from pathlib import Path
from shapely.geometry import LineString
selected=[184, 2231, 2675, 976, 3184, 831, 1418, 1177, 2453, 1795, 3090, 5781, 6489, 2055, 4696, 866, 2902, 433, 4473, 6365, 5844, 103, 3678, 1037, 4943, 1201, 2287, 776, 1654, 5950, 4639, 172, 2938, 926, 6326, 3900, 1721, 522, 4753, 2061, 4738, 402, 4083, 1585, 1549, 3504, 4383, 4877, 2656, 130, 4048, 6345, 845, 5212, 3835, 3208, 590, 6274, 3644, 1780, 6063, 2265, 3304, 6018, 1082, 2690, 2625, 5242, 6238, 2814, 5824, 766, 4269, 4580, 3334, 4830, 3443, 4496, 3368, 1588, 2380, 842, 4299, 5796, 2503, 5889, 1357, 5440, 3482, 4517]
source,output=map(Path,sys.argv[1:3])
output.mkdir(exist_ok=True,parents=True)
routes=json.loads((source/'passages.geojson').read_bytes())['features']
lanes=[]
for index in selected:
    f=routes[index]
    p=f['properties']
    if p['passage']!=index:
        raise ValueError("Wrong passage order")
    pts=LineString(f['geometry']['coordinates']).simplify(0.15).coords
    lanes.append({'s': p['ship'].title(), 'n': p['nation'], 'y': p['start'][:4], 'c': [[round(x,2),round(y,2)] for x,y in pts]})
wind=json.loads((source/'wind_arrows.json').read_bytes())
cells={k:[[r[0],r[1],round(r[2]),round(r[3],2)]for r in v] for k,v in wind.items()}
def save(name,obj):
    (output/name).write_bytes(json.dumps(obj,separators=(',',':'),ensure_ascii=False).encode())
credit="DANS CLIWOC 2.1 (10.17026/dans-2bx-dutg, CC0) via Ships Before Steam"
save("lanes.json",{"source":credit,"lanes":lanes})
save("wind.json",{"cols":["lon_centre","lat_centre","from_deg","steadiness"],"source":credit,**cells})
