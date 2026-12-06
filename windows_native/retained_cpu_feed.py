"""Production CPU Package reader for 5060_TEST. The native helper validates protected ACLs."""
import datetime as dt
import json
import math
from pathlib import Path
import re
import subprocess

FIELDS = dict(schema='sidecar-lhm-cpu-package-v1', source='LibreHardwareMonitor', source_version='0.9.6',
              cpu_identity='Intel Core i5-14400F', hardware_identifier='/intelcpu/0', sensor_name='CPU Package',
              sensor_type='Temperature', unit='C')

def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate telemetry field')
        result[key] = value
    return result

class CpuMonitor:
    def __init__(self):
        self.previous = None
        self.retired = set()

    def validate(self, raw, now=None):
        if not 2 <= len(raw) <= 16384:
            raise ValueError('feed size')
        doc = json.loads(raw, object_pairs_hook=unique_fields)
        if not all(doc.get(k) == v for k,v in FIELDS.items()) or doc['host'].upper() != '5060_TEST':
            raise ValueError('source, host or CPU identity')
        if not re.fullmatch(r'/intelcpu/0/temperature/[0-9]+', doc['sensor_identifier']):
            raise ValueError('sensor identifier')
        temp = doc['temperature_c']
        if type(temp) not in (int,float) or not math.isfinite(temp) or not 0 <= temp <= 120:
            raise ValueError('invalid temperature')
        if temp >= 85:
            raise ValueError('CPU reached 85 C')
        inst, seq = doc['publisher_instance'], doc['sequence']
        if not re.fullmatch('[0-9a-f]{32}',inst) or type(seq) is not int or not 1 <= seq < 10**18:
            raise ValueError('publication identity')
        stamp = dt.datetime.fromisoformat(doc['sampled_utc'])
        if stamp.utcoffset() != dt.timedelta(0):
            raise ValueError('non-UTC sample')
        age = ((now or dt.datetime.now(dt.timezone.utc))-stamp).total_seconds()
        if not -2 <= age <= 5:
            raise ValueError('stale or future sample')
        if self.previous:
            last, last_stamp = self.previous
            same = inst == last['publisher_instance']
            if inst in self.retired or doc['sensor_identifier'] != last['sensor_identifier']:
                raise ValueError('publisher replay or sensor changed')
            if doc != last and (stamp <= last_stamp or (same and seq <= last['sequence'])):
                raise ValueError('sample regression')
            if not same:
                self.retired.add(last['publisher_instance'])
        self.previous = (doc,stamp)
        return dict(doc,age_seconds=round(age,3))

    def sample(self):
        exe = Path(__file__).resolve().with_name('CpuFeed.exe')
        r = subprocess.run([str(exe)],capture_output=True,timeout=2,check=True)
        return self.validate(r.stdout.decode('utf-8'))
