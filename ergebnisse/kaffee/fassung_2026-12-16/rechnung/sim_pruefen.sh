#!/bin/bash
# Prüft die neuen Zahlen der Fassung vom 16.12.2026 mit dem Code der veröffentlichten Simulation.
# Aufruf im Repository: bash ergebnisse/kaffee/fassung_2026-12-16/rechnung/sim_pruefen.sh
cd "$(dirname "$0")/../../../../simulation/aufarbeitung"
KA=0.19938717547267143
B='"VM_ml":100,"thK0":80,"VK_ml":200,"thU":20,"QW":0,"CT":0'
T=$(mktemp)
cat > $T <<JSON
{"schlank":[
 {"t":45,"tZ":45,"thM":63.2,$B,"kA":$KA},
 {"t":45,"tZ":20,"thM":63.2,$B,"kA":$KA},
 {"t":45,"tZ":45,"thM":63.0,$B,"kA":$KA},
 {"t":45,"tZ":45,"thM":63.5,$B,"kA":$KA},
 {"t":45,"tZ":45,"thM":71.0,$B,"kA":0.09969358773633571},
 {"t":45,"tZ":45,"thM":63.0,"VM_ml":200,"thK0":80,"VK_ml":200,"thU":20,"QW":0,"CT":0,"kA":$KA},
 {"t":45,"tZ":45,"thM":63.5,"VM_ml":200,"thK0":80,"VK_ml":200,"thU":20,"QW":0,"CT":0,"kA":$KA},
 {"t":45,"tZ":0,"thM":70,$B,"kA":$KA},
 {"t":45,"tZ":5,"thM":70,$B,"kA":$KA},
 {"t":45,"tZ":45,"thM":70,$B,"kA":$KA},
 {"t":5,"tZ":5,"thM":77.9,$B,"kA":$KA}
]}
JSON
node js_rechnen.js < $T | python3 -c "
import json,sys
d=json.load(sys.stdin)['schlank']
namen=['63,2 tZ45','63,2 tZ20','63,0 tZ45','63,5 tZ45','kA/2 71,0','200ml 63,0','200ml 63,5','70 sofort','70 nach 5','70 nach 45','5min 77,9']
for n,s in zip(namen,d): print(n.ljust(12), 'th1=%.3f th2=%.3f diff=%.3f' % (s['th1'], s['th2'], s['th1']-s['th2']))
"
rm -f $T
