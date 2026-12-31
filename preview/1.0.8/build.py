import io, json, zipfile, hashlib
import yaml
from pathlib import Path
from jinja2 import Environment

repo=Path('.')
old=json.loads((repo/'manifest.json').read_text())
assert old['version']=='1.0.7', 'Expected 1.0.7 before creating 1.0.8'
with zipfile.ZipFile(repo/'rgb_uhr_update.zip') as archive:
    data={name:archive.read(name) for name in archive.namelist() if not name.endswith('/')}
assert 'packages/rgb_uhr.yaml' in data and 'custom_templates/rgb_uhr.jinja' in data
cfg=yaml.safe_load(data['packages/rgb_uhr.yaml'])
cfg.setdefault('input_select',{})['rgb_uhr_countdown_art']={'name':'RGB Uhr Countdown Art','options':['Dauer','Uhrzeit'],'icon':'mdi:clock-edit-outline'}
cfg.setdefault('input_datetime',{})['rgb_uhr_countdown_zielzeit']={'name':'RGB Uhr Countdown Ziel-Uhrzeit','has_date':False,'has_time':True,'icon':'mdi:clock-end'}
cfg['input_number']['rgb_uhr_countdown_rest_pause']['max']=172800
start=cfg['script']['rgb_uhr_countdown_start']['sequence']
start[1]['variables']={
 'ts':"{{ as_timestamp(now()) | int }}",
 'pause_rest':"{{ states('input_number.rgb_uhr_countdown_rest_pause') | int(0) }}",
 'ziel_unix':"{% set zeit = states('input_datetime.rgb_uhr_countdown_zielzeit') %} {% if zeit not in ['unknown','unavailable',''] %}{% set ziel = today_at(zeit) %}{{ as_timestamp(ziel if ziel > now() else ziel + timedelta(days=1)) | int }}{% else %}0{% endif %}",
 'modus':"{{ states('input_select.rgb_uhr_countdown_art') }}",
 'dauer':"{{ states('input_number.rgb_uhr_countdown_minuten') | int(5) * 60 }}"
}
start.insert(2,{'variables': {'remaining':"{% if pause_rest | int > 0 %}{{ pause_rest | int }}{% elif modus == 'Uhrzeit' and ziel_unix | int > ts | int %}{{ ziel_unix | int - ts | int }}{% elif modus == 'Uhrzeit' %}0{% else %}{{ dauer | int }}{% endif %}"}})
start.insert(3,{'condition':'template','value_template':'{{ remaining | int > 0 }}'})
cfg['script']['rgb_uhr_countdown_reset']['sequence'][-1]['data']['value']="{{ 0 if is_state('input_select.rgb_uhr_countdown_art','Uhrzeit') else states('input_number.rgb_uhr_countdown_minuten') | int(5) * 60 }}"
for group in cfg['template']:
 for s in group.get('sensor',[]):
  if s.get('unique_id')=='rgb_uhr_timer_anzeige_107':
   s['state']="""{% if is_state('input_boolean.rgb_uhr_stoppuhr_laeuft', 'on') %}
  {% set s = states('sensor.rgb_uhr_stoppuhr_sekunden') | int(0) %}
  {{ '%02d:%02d' | format((s // 60) % 100, s % 60) }}
{% elif is_state('input_boolean.rgb_uhr_countdown_laeuft', 'on') and is_state('input_boolean.rgb_uhr_countdown_sichtbar', 'on') %}
  {% set s = states('sensor.rgb_uhr_countdown_restsekunden') | int(0) %}
  {% if s >= 6000 %}{{ '%02d:%02d' | format(s // 3600, (s % 3600) // 60) }}
  {% else %}{{ '%02d:%02d' | format(s // 60, s % 60) }}{% endif %}
{% else %}{{ '' }}{% endif %}"""
   s['attributes']['format']='{{ "HH:MM" if is_state("input_boolean.rgb_uhr_countdown_laeuft", "on") and (states("sensor.rgb_uhr_countdown_restsekunden") | int(0)) >= 6000 else "MM:SS" }}'
data['packages/rgb_uhr.yaml']=('# RGB-Wanduhr 1.0.8 – Countdown bis Uhrzeit\n'+yaml.safe_dump(cfg,sort_keys=False,allow_unicode=True,width=120)).encode()
yaml.safe_load(data['packages/rgb_uhr.yaml'])
Environment().parse(data['custom_templates/rgb_uhr.jinja'].decode())
with zipfile.ZipFile(repo/'rgb_uhr_update.zip','w',zipfile.ZIP_DEFLATED) as z:
 for name,content in data.items():z.writestr(name,content)
with zipfile.ZipFile(repo/'rgb_uhr_update.zip') as z:assert z.testzip() is None
(repo/'manifest.json').write_text(json.dumps({'version':'1.0.8','asset':'rgb_uhr_update.zip','sha256':hashlib.sha256((repo/'rgb_uhr_update.zip').read_bytes()).hexdigest()},indent=2)+'\n')
print('Packaged RGB-Wanduhr 1.0.8')
