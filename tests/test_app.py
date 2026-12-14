from pathlib import Path
from streamlit.testing.v1 import AppTest
APP=Path(__file__).resolve().parents[1]/'app.py'
def test_start_and_guide():
    a=AppTest.from_file(str(APP),default_timeout=120).run()
    assert not a.exception and not a.error,[x.value for x in a.error]
    assert any(m.label=='Original lending' for m in a.metric)
    a.button(key='open_guide').click().run()
    assert not a.exception
    assert any('How to use me — Development Finance' in m.value for m in a.markdown)
    next(b for b in a.button if b.label=='Run SME Growth example').click().run(timeout=120)
    assert not a.exception and not a.error
    a.button(key='preset_Green').click().run(timeout=120)
    assert not a.exception and not a.error
    assert any('Green Investment Loan Scheme' in x.value for x in a.subheader)
    for key in ['Working capital','Housing','Growth']:
        a.button(key='preset_'+key).click().run(timeout=120)
        assert not a.exception and not a.error,[x.value for x in a.exception]
        assert isinstance(next(x for x in a.number_input if x.label=='Requested loan (€)').value,float)
    a.radio(key='nace_level').set_value('Division').run(timeout=120)
    assert not a.exception and not a.error

