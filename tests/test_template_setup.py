import importlib.util
import json
from pathlib import Path
import shutil

import pytest
import yaml

ROOT=Path(__file__).parents[1]
SPEC=importlib.util.spec_from_file_location('configure_model',ROOT/'automation/configure_model.py')
setup=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(setup)


@pytest.fixture
def starter(tmp_path):
    for name in ['README.md','AGENTS.md','mkdocs.yml','docs/index.md','docs/agents.md','config/model.json','examples/run.json']:
        p=tmp_path/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,p)
    return tmp_path


def test_preview_then_apply_preserves_synthetic_fixture(starter):
    before={str(p.relative_to(starter)):p.read_bytes() for p in starter.rglob('*') if p.is_file()}
    result=setup.configure(starter,'test-fire','Test Fire',commons_commit='1'*40,engine_url='https://example.invalid/engine')
    assert not result['applied'] and not result['native_runner']
    assert {str(p.relative_to(starter)):p.read_bytes() for p in starter.rglob('*') if p.is_file()}==before
    result=setup.configure(starter,'test-fire','Test Fire',commons_commit='1'*40,apply=True)
    data=json.loads((starter/'config/model.json').read_text())
    assert data['purpose']=='model' and data['repository']=='Burnament/test-fire'
    assert data['data_commons']['commit']=='1'*40 and not any(data['readiness'].values())
    assert json.loads((starter/'examples/run.json').read_text())['model_id']=='synthetic'
    config=yaml.safe_load((starter/'mkdocs.yml').read_text())
    assert config['site_name']=='Test Fire' and config['site_url'].endswith('/test-fire/')
    assert 'Burnament/test-fire' in (starter/'docs/agents.md').read_text()
    with pytest.raises(ValueError,match='already configured'):setup.configure(starter,'other-fire','Other',apply=True)


@pytest.mark.parametrize('change',[dict(model_id='../bad'),dict(model_id='synthetic'),dict(name=''),dict(name='Two\nLines'),dict(organization='bad/organization'),dict(commons_commit='main'),dict(commons_commit='0'*40),dict(engine_url='http://example.invalid'),dict(engine_url='https://user:pass@example.invalid'),dict(engine_url='https://example.invalid?token=x')])
def test_invalid_identity_has_no_writes(starter,change):
    kwargs=dict(model_id='new-fire',name='New fire');kwargs.update(change)
    before=(starter/'config/model.json').read_bytes()
    with pytest.raises(ValueError):setup.configure(starter,**kwargs,apply=True)
    assert (starter/'config/model.json').read_bytes()==before


def test_cli_preview(starter,capsys):
    setup.main(['--root',str(starter),'--model-id','new-fire','--name','New fire'])
    assert json.loads(capsys.readouterr().out)['applied'] is False


def test_readiness_and_shared_workflow_callers():
    model=json.loads((ROOT/'config/model.json').read_text())
    assert model['purpose'] in ('template','model')
    if model['purpose']=='template':
        assert model['model_id'] is None and not any(model['readiness'].values())
    assert model['data_commons']['repository']=='Burnament/data_supply'
    workflows=['ci.yml','pages.yml','tournament.yml','build-and-push-jupyterlab-image.yml']
    for name in workflows:
        d=yaml.load((ROOT/'.github/workflows'/name).read_text(),Loader=yaml.BaseLoader)
        assert d['permissions']['contents']=='read'
        for job in d['jobs'].values():
            assert job['uses'].startswith('Burnament/administration-/.github/workflows/')
            assert 'steps' not in job
