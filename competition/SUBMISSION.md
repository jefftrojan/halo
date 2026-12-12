# Submission

<!-- One page at most. This file says in words what submission.yaml says in fields, so keep the two in step:
update this file in the same commit as the manifest, and state no number here that the manifest does not hold. -->

## Track

- Track: opt-gemma
- Model: google/gemma-4-26B-A4B-it
- Category (optimization tracks): data-processing
- Reference row (optimization tracks): gemma4-26b-a4b-data-processing-cpu16
- Best-use tracks: lovable ([public Splitframe demo](https://halo-memory-proof.lovable.app)).
- Team lead: @jefftrojan
- Branch of the public fork that holds the final code: `submission-gemma`
- Public writeup: https://halo-memory-proof.lovable.app/writeup#opt-gemma

## What changed and why

Packed raw-text preparation now tokenizes documents in batches and drops rejected documents in the same `Dataset.map` pass. This removes a separate corpus-wide filter. The row and batch paths share EOS and truncation logic, while packed token and document-length digests remain identical to the base.

## Result

On RTX 6000 PRO hardware, the Gemma 4 data-processing reference row ran at **3,297.7 → 4,018.6 input rows/s** (1.2186×, +21.86%). Five interleaved repeats per side used 16 pinned CPU workers and the complete FineWeb Edu `sample-10BT` text sample. The official kit judged the whole-sample point outside noise; input, packed-batch digest, cold-launch, and whole-launch checks passed. The committed [result.json](artifacts/gemma-data-processing-rtx-pro-6000/result.json) contains every repeat.

An independent five-repeat run on the same hardware and final code confirmed **3,282.0 → 3,980.4 rows/s** (1.2128×), outside a 2.23% noise margin, with all checks passing. Its [confirmation result](artifacts/gemma-data-processing-rtx-pro-6000/confirmation-result.json) is included. The manifest also lists the driver logs and archived launch logs and recordings for both runs.

## How to reproduce

```bash
HALO_TEXT_TOKENIZE_BATCHED=1 python scripts/benchmarks/reference/compare.py measure gemma4-26b-a4b-data-processing-cpu16
```

The reference row prepares data on CPU with 16 pinned workers. Our measurements used the CPUs of an RTX 6000 PRO host; no model weights or GPU computation entered the preparation clock. The CPU-only row leaves `run.hardware` empty in the manifest. From an empty scratch root and HF cache on that host, the head command took 1.3 minutes, including the public tokenizer and dataset download. The same command on the base produced the same packed-batch digest.

## What it builds on

Nothing beyond the Halo base and its existing Hugging Face tokenizer and dataset preparation pipeline.
OpenAI Codex (GPT-6) assisted with the implementation and benchmark orchestration.

## Limits

The fast path is opt-in and applies only to packed raw-text offline bakes. H200 runs preserved the output but had wide CPU timing scatter and were scored within noise; their [three-repeat](artifacts/gemma-data-processing-h200/three-repeat-result.json) and [five-repeat](artifacts/gemma-data-processing-h200/five-repeat-result.json) results are included, with no H200 speedup claimed. The SFT step-time experiment was slower and is not part of this candidate.

## Platforms used

Lovable built and iterated Splitframe, the browser-local evidence viewer and writeup. It reads official result JSON for the separate model tracks and keeps a synthetic stress test visibly separate. Lovable did not run the benchmark or generate the measured rates. Its public [GitHub repository](https://github.com/zact-ai/splitframe) is connected to Lovable, and the [demo](https://halo-memory-proof.lovable.app) and [writeup](https://halo-memory-proof.lovable.app/writeup#opt-gemma) are open without sign-in.

## Acknowledgment

<!-- Filled once per participant, after reading the Competition Terms and the README of this branch. -->

- Rules read and accepted by: @jefftrojan, 2026-12-04
