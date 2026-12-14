from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_ipa_output_has_explicit_language_and_display_fallback():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    css = (ROOT / "src" / "web" / "styles.css").read_text(encoding="utf-8")
    assert 'id="ipa" class="result-value ipa" lang="und-fonipa"' in html
    assert '[lang="und-fonipa"]' in css
    for font in ('"Charis SIL"', '"Doulos SIL"', '"DejaVu Sans"'):
        assert font in css
    for feature in ('"ccmp"', '"mark"', '"mkmk"'):
        assert feature in css
    assert "unicode-bidi: isolate" in css
    assert "@import" not in css.lower()
    assert "url(http" not in css.lower()

def test_default_phonetic_view_exposes_all_available_provisional_candidates():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    app = (ROOT / "src" / "web" / "app.js").read_text(encoding="utf-8")
    assert '<option value="exploratory" selected>' in html
    assert 'const level=outputLevel?.value||"exploratory"' in app
    assert '["PROJECT_RULES_SEGMENTAL","EPITRAN_PORT","GOOGLE_WFST"]' in app
