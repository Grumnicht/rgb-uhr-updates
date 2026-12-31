"""Build the cumulative RGB clock 1.0.7 release from the current 1.0.6 ZIP."""
import io, json, zipfile, hashlib
from pathlib import Path
import yaml
from jinja2 import Environment

r=Path('.')
manifest=json.loads((r/'manifest.json').read_text())
if manifest['version']!='1.0.6':
    raise SystemExit('Release changed; manual review required')
with zipfile.ZipFile(r/'rgb_uhr_update.zip') as archive:
    original={x.filename:archive.read(x.filename).decode('utf-8') for x in archive.infolist() if not x.is_dir()}
assert set(original)=={'packages/rgb_uhr.yaml','custom_templates/rgb_uhr.jinja'},set(original)

base=yaml.safe_load(original['packages/rgb_uhr.yaml'])
timer=yaml.safe_load((r/'preview/1.0.7/rgb_uhr_timer.yaml').read_text())
for key,value in timer.items():
    if key in ['template','automation']:
        base[key].extend(value)
    else:
        if key in base:
            assert not (base[key].keys() & value.keys()),f'Duplicate entity: {key}'
            base[key].update(value)
        else:
            base[key]=value
original['packages/rgb_uhr.yaml']='# RGB-Wanduhr 1.0.7: Countdown und Stoppuhr\n'+yaml.safe_dump(base,sort_keys=False,allow_unicode=True,width=1000)

j=original['custom_templates/rgb_uhr.jinja']
for side,bereich,part,qty,segments in [
 ('d4','stunden','[0:2]',36,'[[[23,24],[14,15],[16,17],[18,19],[27,28],[25,26],[20,21]], [[0,1],[2,3],[4,5],[8,9],[10,11],[12,13],[6,7]]]'),
 ('d5','minuten','[3:5]',32,'[[[3,4],[5,6],[23,24],[27,28],[29,30],[1,2],[25,26]], [[9,10],[11,12],[15,16],[17,18],[21,22],[7,8],[19,20]]]')]:
    marker="{%- elif is_state('input_boolean.rgb_uhr_manuell_"+side+"', 'on') and manuell | length == "+('216' if side=='d4' else '192')+' -%}'
    assert j.count(marker)==1
    insert="""{%- elif states('sensor.rgb_uhr_timer_anzeige') | trim | length == 5 and state_attr('sensor.rgb_uhr_timer_anzeige', 'art') in ['stoppuhr', 'countdown'] -%}
{%- set zeichen_timer = states('sensor.rgb_uhr_timer_anzeige') | trim -%}
{%- set zeichen = zeichen_timer__PART__ -%}
{%- set maske = [63,6,91,79,102,109,125,7,127,111] -%}
{%- set ziffer = __SEGMENTS__ -%}
{%- set farbe_hex = farbe('__COLOR__') -%}
{%- set punkt = namespace(ids=[]) -%}
{%- for d in range(2) -%}
  {%- for s in range(7) -%}
    {%- if (maske[zeichen[d] | int] // (2 ** s)) % 2 == 1 -%}
      {%- set punkt.ids = punkt.ids + ziffer[d][s] -%}
    {%- endif -%}
  {%- endfor -%}
{%- endfor -%}
__DOT__
{%- for i in range(__COUNT__) -%}{{ farbe_hex if i in punkt.ids else '000000' }}{%- endfor -%}
"""
    insert=(insert.replace('__PART__',part).replace('__SEGMENTS__',segments).replace('__COLOR__',bereich).replace('__COUNT__',str(qty)).replace('__DOT__',"{%- if now().second % 2 == 0 -%}{%- set punkt.ids = punkt.ids + [0,31] -%}{%- endif -%}" if side=='d5' else ''))
    j=j.replace(marker,insert+marker,1)
marker='{%- if not aktiv -%}'
assert j.count(marker)==1
j=j.replace(marker,"{%- if is_state('input_boolean.rgb_uhr_stoppuhr_laeuft', 'on') -%}\n{{ raw }}\n{%- elif not aktiv -%}",1)
Environment().parse(j)
original['custom_templates/rgb_uhr.jinja']=j
out=io.BytesIO()
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for key in ['packages/rgb_uhr.yaml','custom_templates/rgb_uhr.jinja']:
        z.writestr(key,original[key])
blob=out.getvalue()
with zipfile.ZipFile(io.BytesIO(blob)) as z:
    assert set(z.namelist())==set(original)
assert yaml.safe_load(original['packages/rgb_uhr.yaml'])==base
(r/'rgb_uhr_update.zip').write_bytes(blob)
(r/'manifest.json').write_text(json.dumps({'version':'1.0.7','asset':'rgb_uhr_update.zip','sha256':hashlib.sha256(blob).hexdigest()},indent=2)+'\n')
print('Release 1.0.7:',len(blob),'bytes',hashlib.sha256(blob).hexdigest())
