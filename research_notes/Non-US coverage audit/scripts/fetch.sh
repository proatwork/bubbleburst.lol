#!/bin/sh
# Download every input used by the scripts in this folder into $BB_DATA (default: ./data next to this file).
# Then run `python prep.py`, `python breadth.py` and `python breadth2.py` once (later scripts read their pickles),
# then any analysis script. Needs curl, unzip and Python with pandas.
set -e
D="${BB_DATA:-$(cd "$(dirname "$0")" && pwd)/data}"; mkdir -p "$D/banks" "$D/oecd" "$D/live"; cd "$D"
for f in WS_CREDIT_GAP WS_DSR WS_SPP WS_TC; do
  curl -sfL -o $f.zip https://data.bis.org/static/bulk/${f}_csv_flat.zip && mkdir -p $f && unzip -o -q $f.zip -d $f
done
B=https://stats.bis.org/api/v2/data/dataflow/BIS
curl -sf -o gli.csv   "$B/WS_GLI/1.0/Q.USD.3P.N.A.I.B.771?format=csv"
curl -sf -o gli4t.csv "$B/WS_GLI/1.0/Q.USD.4T.N.A.I.B.771?format=csv"
curl -sf -o lbs4t.csv "$B/WS_LBS_D_PUB/1.0/Q.G.C.A.TO1.A.5J.A.5A.A.4T.N?format=csv"
curl -sf -o live/cg.csv    "$B/WS_CREDIT_GAP/1.0/Q..P.A.A?format=csv&lastNObservations=13"
curl -sf -o live/spp.csv   "$B/WS_SPP/1.0/Q..R.628?format=csv&lastNObservations=13"
curl -sf -o live/tcusd.csv "$B/WS_TC/2.0/Q..P.A.M.USD.A?format=csv&lastNObservations=13"
curl -sf -o live/tch.csv   "$B/WS_TC/2.0/Q..H.A.M.770.A?format=csv&lastNObservations=13"
curl -sf -o fsi.csv https://www.financialresearch.gov/financial-stress-index/data/fsi.csv
for c in IT DE ES FR; do curl -sf -o irs_$c.csv "https://data-api.ecb.europa.eu/service/data/IRS/M.$c.L.L40.CI.0000.EUR.N.Z?format=csvdata"; done
F=https://fred.stlouisfed.org/graph/fredgraph.csv?id=
for s in NASDAQNQDMEU3010 NASDAQNQJP3010 NASDAQNQEM3010 NASDAQNQUSB3010 NASDAQNQGB3010; do curl -sf --max-time 90 -o banks/$s.csv "$F$s"; done
curl -sf --max-time 90 -o t10y3m.csv "${F}T10Y3M"
for c in DE GB JP FR IT CA AU ES NL SE CH KR; do for s in IRLTLT01${c}M156N IR3TIB01${c}M156N; do curl -sf --max-time 90 -o oecd/$s.csv "$F$s"; done; done
echo "data in $D"
