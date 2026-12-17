"""Burmese → Ukrainian phonetic-graphemic correspondence system."""
from .parser import parse_burmese, normalize_burmese, segment_graphemes, segment_syllables
from .numeric import NumericContextRequired, spellout_cardinal, expand_numeric_tokens
from .ipa import to_ipa
from .phonology import load_phonology_registry, phonologize_syllable
from .ukrainian import ipa_to_ukrainian
from .practical import practical_from_ipa, rank_ukrainian_candidates, transcribe_ipa
from .explain import explain
from .rule_engine import RuleBasedBurmeseEngine
from .crosscheck import CrossCheckEngine, needs_crosscheck
from .hybrid import (
    HybridBurmeseEngine, create_hybrid_engine, make_google_wfst_backend,
    make_myg2p_dictionary_backend, make_epitran_backend, make_command_backend,
    make_consensus_backend,
)

__all__ = [
    "parse_burmese", "normalize_burmese", "segment_graphemes",
    "spellout_cardinal", "expand_numeric_tokens", "NumericContextRequired",
    "segment_syllables", "to_ipa", "load_phonology_registry",
    "phonologize_syllable", "ipa_to_ukrainian",
    "practical_from_ipa", "rank_ukrainian_candidates", "transcribe_ipa",
    "explain", "RuleBasedBurmeseEngine", "HybridBurmeseEngine",
    "create_hybrid_engine", "make_google_wfst_backend", "make_myg2p_dictionary_backend",
    "make_epitran_backend", "make_command_backend", "make_consensus_backend",
    "CrossCheckEngine", "needs_crosscheck",
]
