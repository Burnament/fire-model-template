"""Preview or apply model identity; synthetic fixtures and shared contracts stay intact."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


def configure(root, model_id, name, *, organization='Burnament', commons_commit=None, engine_url=None, apply=False):
    root=Path(root)
    if not re.fullmatch(r'[a-z][a-z0-9-]{1,62}',model_id) or model_id in ('synthetic','fire-model-template'):
        raise ValueError('Choose a real lowercase model slug, excluding synthetic/template IDs')
    if not name.strip() or any(c in name for c in '\r\n') or len(name)>120:
        raise ValueError('Use a nonempty single-line display name of at most 120 characters')
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9-]{0,38}',organization):
        raise ValueError('Invalid organization slug')
    if commons_commit is not None and (not re.fullmatch(r'[0-9a-f]{40}',commons_commit) or commons_commit=='0'*40):
        raise ValueError('Pin the data commons with a real full commit SHA')
    if engine_url is not None:
        u=urlsplit(engine_url)
        if u.scheme!='https' or not u.netloc or u.username or u.password or u.query or u.fragment:
            raise ValueError('Use a canonical HTTPS engine URL without credentials or query strings')
    model=json.loads((root/'config/model.json').read_text())
    if model['purpose']!='template':
        raise ValueError('Repository is already configured; review subsequent changes explicitly')
    repository=f'{organization}/{model_id}'
    model.update(purpose='model',model_id=model_id,display_name=name.strip(),repository=repository)
    model['engine']['source_url']=engine_url
    model['data_commons']['commit']=commons_commit
    updates={'config/model.json':json.dumps(model,indent=2)+'\n'}
    native_path=root/'config/native.json'
    if native_path.exists():
        native=json.loads(native_path.read_text());native['model_id']=model_id
        updates['config/native.json']=json.dumps(native,indent=2)+'\n'
    for path,title in [('README.md',name),('docs/index.md',name)]:
        text=(root/path).read_text()
        updates[path]='# '+title+'\n'+text.split('\n',1)[1]
    lines=(root/'mkdocs.yml').read_text().splitlines()
    lines=[line for line in lines if not line.startswith(('site_name:','site_url:','repo_url:'))]
    updates['mkdocs.yml']='site_name: '+json.dumps(name)+'\nsite_url: https://'+organization.lower()+'.github.io/'+model_id+'/\nrepo_url: https://github.com/'+repository+'\n'+'\n'.join(lines)+'\n'
    template_role='The minimal shared starter for future repositories. Preserve generic contracts and agent-readiness scaffolding; do not impersonate a real fire model.'
    model_role='This model’s engine integration, native input transformations, output extraction and technical documentation. Use data_supply for shared sources, administration for orchestration and analytics for scoring.'
    for path in ['AGENTS.md','docs/agents.md']:
        text=(root/path).read_text().replace('Burnament/fire-model-template',repository).replace(template_role,model_role)
        updates[path]=text
    if apply:
        for path,text in updates.items():(root/path).write_text(text)
    return dict(applied=apply,repository=repository,files=sorted(updates),data_commons_pinned=commons_commit is not None,
                native_runner=False,upstream_reference_case=False,accepted_tournament_run=False)


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--model-id',required=True);p.add_argument('--name',required=True)
    p.add_argument('--organization',default='Burnament');p.add_argument('--commons-commit')
    p.add_argument('--engine-url');p.add_argument('--apply',action='store_true')
    a=p.parse_args(argv)
    print(json.dumps(configure(a.root,a.model_id,a.name,organization=a.organization,
        commons_commit=a.commons_commit,engine_url=a.engine_url,apply=a.apply),indent=2))


if __name__=='__main__':main()
