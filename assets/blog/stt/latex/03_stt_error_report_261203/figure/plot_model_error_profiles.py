#!/usr/bin/env python3
"""Reproduce Figure 3 for each evaluated model using the paired error counts."""

from collections import Counter, defaultdict
import csv
from pathlib import Path
from statistics import mean
import sys

FIGURES = Path(__file__).resolve().parent
ROOT = FIGURES.parents[2]
sys.path.insert(0, str(ROOT / "code/02_fine_tuning"))

from stt_evaluation.cer_breakdown import CONDITIONS, ERROR_TYPES, plot_error_profiles
from stt_evaluation.tail_metrics import write_csv


OUTPUTS = ROOT / "code/02_fine_tuning/outputs"
MODELS = (
    ("whisper", "cer_breakdown_by_tail"),
    ("cohere_2b", "cer_breakdown_cohere_2b"),
    ("cohere_nano", "cer_breakdown_cohere_nano"),
    ("teamuniva", "cer_breakdown_teamuniva"),
)
METRICS = (*ERROR_TYPES, "cer")


def aggregate(path, models):
    responses = defaultdict(dict)
    lengths = defaultdict(Counter)
    scores = defaultdict(Counter)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            tail = int(row["tail_seconds"])
            recording, wav = row["recording"], row["audio_file"]
            pid, _, _ = recording.partition("-")
            key = recording, wav
            if tail not in CONDITIONS or key in responses[tail] or not pid.isdecimal():
                raise ValueError(f"Invalid or duplicate response {tail}s/{recording}/{wav} in {path}")
            length = int(row["reference_characters"])
            responses[tail][key] = length
            lengths[tail][pid] += length
            for model in models:
                counts = {error: int(row[f"{model}_{error}"]) for error in ERROR_TYPES}
                counts["cer"] = int(row[f"{model}_character_errors"])
                if counts["cer"] != sum(counts[error] for error in ERROR_TYPES):
                    raise ValueError(f"Inconsistent CER counts for {model}: {tail}s/{recording}/{wav}")
                scores[tail, model, pid].update(counts)

    if not responses[0] or any(responses[tail] != responses[0] for tail in CONDITIONS):
        raise ValueError(f"Expected the same response set in all seven conditions: {path}")

    profiles = {model: {} for model in models}
    for tail in CONDITIONS:
        by_speaker = lengths[tail]
        characters = by_speaker.total()
        for model in models:
            for metric in METRICS:
                counts = {pid: scores[tail, model, pid][metric] for pid in by_speaker}
                total = sum(counts.values())
                profiles[model][tail, metric] = {
                    "model": model,
                    "nominal_tail_seconds": tail,
                    "metric": metric,
                    "speakers": len(by_speaker),
                    "utterances": len(responses[tail]),
                    "reference_characters": characters,
                    "errors": total,
                    "pooled_percent": 100 * total / characters,
                    "speaker_mean_percent": mean(100 * count / by_speaker[pid] for pid, count in counts.items()),
                }
    return profiles


def main():
    profiles = aggregate(OUTPUTS / "cohere_transcribe_full/paired_transcripts.csv",
                         ("whisper", "cohere_2b", "cohere_nano"))
    profiles.update(aggregate(OUTPUTS / "teamuniva_test/paired_transcripts.csv", ("teamuniva",)))
    peak = max(row[method] for profile in profiles.values() for row in profile.values()
               if row["metric"] == "cer" for method in ("pooled_percent", "speaker_mean_percent"))
    for model, filename in MODELS:
        plot_error_profiles(profiles[model], list(CONDITIONS), FIGURES, filename,
                            "Maximum additional audio after speech (s)",
                            formats=("pdf",), y_limit=peak * 1.13 if peak else 1)
    write_csv(FIGURES.parent / "data/cer_breakdown_by_model.csv",
              [row for profile in profiles.values() for row in profile.values()])


if __name__ == "__main__":
    main()
