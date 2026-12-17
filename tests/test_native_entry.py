import importlib.util
import json
from pathlib import Path
import sys
import pytest

ROOT=Path(__file__).parents[1]
spec=importlib.util.spec_from_file_location('native_entry',ROOT/'automation/run_native.py');native=importlib.util.module_from_spec(spec);spec.loader.exec_module(native)


@pytest.fixture
def local(tmp_path,monkeypatch):
    repo=tmp_path/'model';(repo/'config').mkdir(parents=True)
    (repo/'config/native.json').write_text(json.dumps(dict(model_id='model',status='not-configured')))
    monkeypatch.setattr(native,'__file__',str(repo/'automation/run_native.py'))
    return repo


def test_status(local,monkeypatch,capsys):
    monkeypatch.setattr(sys,'argv',['run','--status']);assert native.main()==0
    assert json.loads(capsys.readouterr().out)['status']=='not-configured'


@pytest.mark.parametrize('mode',['deferred','case','output','admin','identity'])
def test_entry_refuses_unready_execution(local,monkeypatch,mode):
    args=['run','--output',str(local/'new')]
    if mode=='deferred':(local/'config/native.json').write_text(json.dumps(dict(model_id='model',status='deferred-licensed')))
    if mode not in ('deferred','case'):(local/'config/native-case.json').write_text(json.dumps(dict(model_id='wrong' if mode=='identity' else 'model')))
    if mode=='output':args=['run']
    if mode=='identity':
        admin=local.parent/'administration-';(admin/'automation').mkdir(parents=True);(admin/'automation/measure_native.py').write_text('')
    monkeypatch.setattr(sys,'argv',args)
    with pytest.raises(SystemExit):native.main()


@pytest.mark.parametrize('status,expected',[('completed',0),('failed',1)])
def test_entry_calls_selected_measurement_module(local,monkeypatch,status,expected):
    (local/'config/native-case.json').write_text(json.dumps(dict(model_id='model')))
    admin=local.parent/'administration-';(admin/'automation').mkdir(parents=True)
    (admin/'automation/measure_native.py').write_text('def measure(*args,**kwargs):return '+repr(dict(status=status)))
    monkeypatch.setattr(sys,'argv',['run','--output',str(local/'new')]);assert native.main()==expected


def test_adoption_sets_native_identity(tmp_path):
    import shutil
    from automation.configure_model import configure
    for name in ['README.md','AGENTS.md','mkdocs.yml','docs/index.md','docs/agents.md','config/model.json','config/native.json']:
        p=tmp_path/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,p)
    configure(tmp_path,'new-fire','New fire',apply=True)
    assert json.loads((tmp_path/'config/native.json').read_text())['model_id']=='new-fire'
