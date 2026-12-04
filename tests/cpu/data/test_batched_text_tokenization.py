#!/usr/bin/env python
"""Batched raw-text tokenization keeps the ordered per-document token and rejection contract."""

import pytest
from datasets import Dataset

from halo.data.preprocessed.metadata import PreprocessingConfig
from halo.data.preprocessed.tokenization import tokenize_dataset
from tests.common.tiny_models import word_level_tokenizer


@pytest.mark.parametrize("append_eos", [False, True])
def test_batched_text_matches_row_tokenization_with_rejections_and_overflow(
    tmp_path, monkeypatch, append_eos
):
    tokenizer = word_level_tokenizer(["one", "two", "three", "four", "five", "six"])
    # Worker zero starts with an all-rejected writer batch; worker one contains real rows. Long rows test the
    # truncate/pack distinction and the slot reserved for EOS.
    texts = [""] * 1025 + [None, "one two", "one two three four five six", "six", "three four"] * 55
    dataset = Dataset.from_dict({"text": texts})
    config = PreprocessingConfig(
        model_name_or_path="local/word-level",
        mode="text",
        max_length=4,
        num_proc=2,
        pack_sequences=True,
        append_eos=append_eos,
    )
    monkeypatch.setenv("HF_DATASETS_CACHE", str(tmp_path / "datasets"))
    monkeypatch.delenv("HALO_TEXT_TOKENIZE_BATCHED", raising=False)
    baseline = tokenize_dataset(dataset, tokenizer, config)
    monkeypatch.setenv("HALO_TEXT_TOKENIZE_BATCHED", "1")
    batched = tokenize_dataset(dataset, tokenizer, config)
    monkeypatch.delenv("HALO_TEXT_TOKENIZE_BATCHED")
    assert batched.column_names == baseline.column_names
    assert batched.to_dict() == baseline.to_dict()


def test_batched_text_rejects_an_empty_corpus(tmp_path, monkeypatch):
    tokenizer = word_level_tokenizer(["one"])
    config = PreprocessingConfig(
        model_name_or_path="local/word-level",
        mode="text",
        max_length=4,
        num_proc=2,
        pack_sequences=True,
    )
    monkeypatch.setenv("HF_DATASETS_CACHE", str(tmp_path / "datasets"))
    monkeypatch.setenv("HALO_TEXT_TOKENIZE_BATCHED", "1")
    with pytest.raises(ValueError, match="Every example.*dropped during tokenization"):
        tokenize_dataset(Dataset.from_dict({"text": [""] * 256}), tokenizer, config)


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))
