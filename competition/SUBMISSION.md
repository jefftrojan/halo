# Submission

## Track

- Track: opt-mistral
- Model: mistralai/Mistral-Small-4-119B-2603
- Category: data-processing
- Reference row: mistral-small-4-data-processing-cpu16
- Best-use tracks: None.
- Team lead: @jefftrojan
- Branch of the public fork that holds the final code: submission-mistral
- Public writeup: https://halo-memory-proof.lovable.app/writeup#opt-mistral

## What changed and why

Packed raw-text preparation now tokenizes documents in batches and drops rejected documents in the same `Dataset.map` pass. This removes a separate corpus-wide filter. The row and batch paths share EOS and truncation logic, preserving the exact ordered packed output.

## Result

The official Mistral Small 4 data-processing reference row ran at **4,371.0 → 5,578.2 input rows/s** (1.2762×, +27.62%). Five interleaved repeats per side used 16 pinned CPU workers and the complete FineWeb Edu `sample-10BT` text sample. The official kit judged the whole-sample point outside its 1.28% noise margin. The input, packed-batch digest, cold-launch, and whole-launch checks passed on every repeat. The [result](artifacts/mistral-small-4-data-processing-rtx-pro-6000/result.json), [driver log](artifacts/mistral-small-4-data-processing-rtx-pro-6000/driver.log), and [launch evidence](artifacts/mistral-small-4-data-processing-rtx-pro-6000/launch-evidence.tgz) are included.

## How to reproduce

```bash
HALO_TEXT_TOKENIZE_BATCHED=1 python scripts/benchmarks/reference/compare.py measure mistral-small-4-data-processing-cpu16
```

The row uses 16 CPU workers pinned to CPUs 0–15. The measured host class was RTX 6000 PRO, but the row performs CPU data preparation and does not train on the GPU. The same command on the base produces the same ordered packed-batch digest.

## What it builds on

Nothing beyond the Halo base and its existing Hugging Face tokenizer and dataset preparation pipeline. OpenAI Codex (GPT-6) assisted with the implementation and benchmark orchestration.

## Limits

The fast path is opt-in and applies only to packed raw-text offline bakes. The separate Gemma result uses the same code but has its own evidence and submission branch.

## Acknowledgment

- Rules read and accepted by: @jefftrojan, 2026-12-04
