"""Standard library validator for the version 1 schema."""
import json, re

def validate(brief, skill):
    refs = skill/'references'
    schema = json.loads((refs/'brief.schema.json').read_text())
    maps = json.loads((refs/'maps.json').read_text())
    def check(value, rule, path):
        def require(ok):
            if not ok:
                raise ValueError('Invalid or missing '+path)
        if 'const' in rule:
            require(type(value) in (int,float) and value==rule['const'])
            return
        require(type(value) is {'array':list,'object':dict,'string':str,'boolean':bool}[rule['type']])
        if 'enum' in rule:
            require(value in rule['enum'])
        if 'pattern' in rule:
            require(re.fullmatch(rule['pattern'],value))
        if isinstance(value,dict):
            require(set(rule['required']) <= set(value) <= set(rule['properties']))
            for key,item in value.items():
                check(item,rule['properties'][key],path+'.'+key)
        if isinstance(value,list):
            require(rule['minItems'] <= len(value) <= rule['maxItems'])
            for i,item in enumerate(value):
                check(item,rule['items'],path+'['+str(i)+']')
    check(brief,schema,'brief')
    for i,(s,m) in enumerate(zip(brief['slides'],maps[str(len(brief['slides']))]),1):
        if [s['role'],s['format']] != m[:2]:
            raise ValueError('Check role and format on slide '+str(i))

if __name__ == '__main__':
    import sys
    from pathlib import Path
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python3 scripts/validate.py brief.json')
    try:
        validate(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')), Path(__file__).resolve().parents[1])
    except (ValueError,OSError) as error:
        raise SystemExit(str(error))
    print('Valid carousel brief')
