"""Normalization layer for OIWER.

This is a faithful copy of the normalization from the original
``oiwer_core_updated.py`` (``lang_codes``, ``clean_lattice``,
``refine_sentence``, ``normalize_sentence``), with one performance-only change:
the ``IndicNormalizerFactory`` and the per-language normalizer are built once
and cached, instead of being rebuilt on every call. The normalizer is
deterministic and stateless per call, so cached output is identical to the
original -- the parity test asserts this.
"""
import re
import string

from indicnlp.normalize.indic_normalize import IndicNormalizerFactory

lang_codes = {
    'assamese': 'as',
    'bengali': 'bn',
    'bodo': 'brx',
    'dogri': 'doi',
    'gujarati': 'gu',
    'hindi': 'hi',
    'kannada': 'kn',
    'kashmiri': 'ks',
    'konkani': 'kok',
    'maithili': 'mai',
    'malayalam': 'ml',
    'manipuri': 'mni',
    'marathi': 'mr',
    'nepali': 'ne',
    'odia': 'or',
    'punjabi': 'pa',
    'sanskrit': 'sa',
    'santali': 'sat',
    'sindhi': 'sd',
    'tamil': 'ta',
    'telugu': 'te',
    'urdu': 'ur',
    'chattisgarhi': 'hi',
    'bhojpuri': 'hi',
}

# Languages for which indicnlp normalization is skipped (matches the original).
SKIP_NORMALIZATION = {'ur', 'kok', 'mai', 'doi', 'sat', 'mni', 'brx', 'ks'}

# --- cached normalizers (perf-only; output identical to rebuilding each call) ---
_FACTORY = IndicNormalizerFactory()
_NORMALIZER_CACHE = {}
# Constant translation table used by normalize_sentence (built once).
_NORM_STRIP_TABLE = str.maketrans('', '', string.punctuation + "।۔'-")


def _get_normalizer(lang_code):
    normalizer = _NORMALIZER_CACHE.get(lang_code)
    if normalizer is None:
        normalizer = _FACTORY.get_normalizer(lang_code)
        _NORMALIZER_CACHE[lang_code] = normalizer
    return normalizer


def clean_lattice(lattice):
    if not isinstance(lattice, list):
        return lattice

    cleaned_lattice = []
    for sublist in lattice:
        valid_items = [item for item in sublist if isinstance(item, str) and item.strip() != ""]
        if valid_items:
            cleaned_lattice.append(valid_items)

    return cleaned_lattice


def normalize_sentence(sentence, lang_code):
    normalizer = _get_normalizer(lang_code)
    sentence = sentence.translate(_NORM_STRIP_TABLE)
    normalized_sentence = normalizer.normalize(sentence)
    return normalized_sentence


def _build_refine_table():
    # Assembled from constants only, so the resulting translation table is
    # identical on every build. Run once at import (see _REFINE_TABLE below)
    # instead of on every refine_sentence call.
    replacements = {
        '॥': ' ',  # ॥
        '।': ' ',  # ।
        '۔': ' ',  # ۔
        '‘': '',   # ‘
        '–': ' ',  # –
        '’': ' ',  # ’
        'ʼ': '',   # ʼ
        '°': ' ',  # °
        '¬': ' ',  # ¬
        'ۭ': ' ',  # ۭ
        '۪': ' ',  # ۪
        '‑': ' ',  # ‑
        '—': ' ',  # —
        '​': '',   # zero width space
        '‌': '',   # zero width non-joiner
        '‍': '',   # zero width joiner
        '´': '',   # ´
        ',': '',
        '\u200E': '',   # left-to-right mark
        '\u200F': '',   # right-to-left mark
        '“': '',   # “
        '”': '',   # ”
    }

    for char in string.punctuation:
        if char not in replacements:
            replacements[char] = ' '

    return str.maketrans(replacements)


# Built once at import; refine_sentence just applies it.
_REFINE_TABLE = _build_refine_table()


def refine_sentence(sentence):
    try:
        return sentence.translate(_REFINE_TABLE)
    except Exception:
        return ""


def standardize_hypothesis(hypothesis, iso_code):
    """Normalize a hypothesis string into the list of words the DP consumes."""
    hypothesis = refine_sentence(hypothesis)
    if (iso_code in lang_codes.values()) and (iso_code not in SKIP_NORMALIZATION):
        hypothesis = normalize_sentence(hypothesis, iso_code)
    hypothesis = re.sub(' +', ' ', hypothesis).strip()
    hypothesis = re.sub('\t+', ' ', hypothesis).strip()
    return hypothesis.lower().split()


def standardize_reference_lists(reference_lists, iso_code):
    """Normalize a reference lattice into the standardized variation lists."""
    reference_lists = clean_lattice(reference_lists)
    standardized = []
    for words in reference_lists:
        words = [refine_sentence(variation) for variation in words]
        if (iso_code in lang_codes.values()) and (iso_code not in SKIP_NORMALIZATION):
            words = [normalize_sentence(variation, iso_code) for variation in words]
        words = [re.sub(' +', ' ', variation).strip() for variation in words]
        words = [re.sub('\t+', ' ', variation).strip() for variation in words]
        words = [v.lower() for v in words]
        words = list(dict.fromkeys(words))
        standardized.append(words)
    return standardized
