import pytest
import web.anchorjump as mod

CASES = [
    ("anc_toolbar_offset", (1,)),
    ("anc_recalc_after_load", (1,)),
    ("anc_back_restore", (1,)),
    ("anc_link_encode", (1,)),
    ("anc_id_unique", (1,)),
    ("anc_element_visible", (1,)),
    ("load_anchorjump", (1,)),
    ("build_anchorjump", (1,)),
    ("render_anchorjump", (1,)),
    ("validate_anchorjump", (1,)),
    ("metrics_anchorjump", (1,)),
    ("audit_anchorjump", (1,)),
    ("fallback_anchorjump", (1,)),
    ("determinism_anchorjump", (1,)),
    ("replay_anchorjump", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
