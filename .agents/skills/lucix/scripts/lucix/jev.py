"""Ask Jev about chunks (cached) and turn the answers into signal-to-noise metrics.

Every call goes through `system_one()`, memoized with `diskcache` (one SQLite file, compressed JSON values),
keyed on the state, the questions and the model. Asking again replays the saved answer for free.
- LUCIX_CACHE    the cache folder. Default: the user's cache folder (platformdirs), e.g. ~/Library/Caches/lucix
                 on macOS. The experiments use the repo's results/jev_cache/ (experiments/__init__.py).
- LUCIX_REPLAY=1 turns a cache miss into an error: proves a result replays without an API key.

Answers come back as numbers in 0..1: a Noul's probability of yes, or a Score's position divided
by its top level. `signal_share()`, `p_needed()` and `snr()` below are plain functions of those
numbers, so retuning them needs no new calls.
"""

import hashlib
import json
import os
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from pathlib import Path

import numpy as np
import platformdirs
from diskcache import Cache, JSONDisk
from typesafe_sdk import TypeSafeClient

MODEL = "jev-1.14.0"  # pinned: the calibrations below were fitted against this version
PRICE = 0.042  # $ per million input tokens for jev-1.14.0 (TypeSafe docs); output tokens are free

REPLAY = os.environ.get("LUCIX_REPLAY") == "1"


@cache
def store() -> Cache:
    """The answer cache, opened on first use, so LUCIX_CACHE can be set any time before the first request."""
    folder = os.environ.get("LUCIX_CACHE") or platformdirs.user_cache_dir("lucix")
    return Cache(folder, disk=JSONDisk, disk_compress_level=6,
                 disk_min_file_size=2**24)  # keep every answer inside the SQLite file


@cache
def client() -> TypeSafeClient:
    return TypeSafeClient(model=MODEL)  # reads TYPESAFE_API_KEY


def system_one(state_json: str, questions_json: str, model: str) -> dict:
    """One raw Jev request, cached. Arguments are JSON strings so the key is exactly what was sent."""
    key = hashlib.sha256("|".join(["system_one", state_json, questions_json, model]).encode()).hexdigest()
    if (cached := store().get(key)) is not None:
        return cached
    if REPLAY:
        raise RuntimeError("cache miss with LUCIX_REPLAY=1: refusing to call Jev")
    response = client().system_one(
        state=json.loads(state_json), questions=json.loads(questions_json), model=model
    )
    result = {
        "model": response.model,  # the versioned model that answered
        "input_tokens": response.usage.input_tokens,
        "answers": {key: answer.model_dump(mode="json") for key, answer in response.answers.items()},
    }
    store().set(key, result)
    return result


def to_number(answer: dict) -> float:
    """A Noul's probability of yes, or a Score's position on 0..1."""
    if answer["type"] == "noul":
        return answer["noul"]
    return answer["score"] / (len(answer["legend"]) - 1)


def request(state: dict, questions: dict) -> dict:
    """Ask every question about one state; return the raw result: model, input_tokens, answers."""
    questions_json = json.dumps(
        {key: q.model_dump(mode="json", exclude_none=True) for key, q in questions.items()}
    )
    return system_one(json.dumps(state, ensure_ascii=False), questions_json, MODEL)


def numbers(result: dict) -> dict[str, float]:
    """{question id: number in 0..1} from a raw result."""
    return {key: to_number(answer) for key, answer in result["answers"].items()}


def ask(state: dict, questions: dict) -> dict[str, float]:
    return numbers(request(state, questions))


def request_many(states: list[dict], questions: dict) -> list[dict]:
    """`request()` for many states, 8 at a time; results keep the order of `states`."""
    with ThreadPoolExecutor(max_workers=8) as pool:
        return list(pool.map(lambda state: request(state, questions), states))


def ask_many(states: list[dict], questions: dict) -> list[dict[str, float]]:
    return [numbers(result) for result in request_many(states, questions)]


# Calibration, read off experiment E1 (results/e1_noise.md, "Calibration" table) and never tuned
# on E2. Jev's `noise_share` answer ranks noise almost perfectly but overstates it (about 0.56 at a
# true 30%). These points map the answer onto the true share of noise tokens, linearly in between.
NOISE_SHARE_ANSWER = [0.0, 0.037, 0.559, 0.834, 0.970, 1.0]  # mean noise_share answer ...
TRUE_NOISE_SHARE = [0.0, 0.0, 0.297, 0.511, 0.753, 1.0]  # ... at this true share of noise


def signal_share(answers: dict[str, float]) -> float:
    """Estimated share (0..1) of the chunk's tokens that carry signal: 1 - calibrated `noise_share`.

    E1 found that averaging in the other intrinsic answers only dilutes `noise_share` (they detect
    which noise is present, not how much). They stay in the request as diagnostics.
    """
    noise = np.interp(answers["noise_share"], NOISE_SHARE_ANSWER, TRUE_NOISE_SHARE)
    return 1 - float(noise)


# Calibration of the task question `needed`, fitted by experiments/calibrate_needed.py on 12,035 labelled
# (task, chunk) pairs (E2 and E5) and validated on held-out datasets (results/calibration.md). Jev's
# `needed` ranks chunks well but is over-confident: about a quarter of chunks answered 0.8 are needed.
_NEEDED = json.loads((Path(__file__).parent / "needed_calibration.json").read_text())


def p_needed(needed):
    """Probability that a chunk holds information the task needs, given Jev's `needed` answer(s)."""
    return np.interp(needed, _NEEDED["needed"], _NEEDED["p_needed"])


def snr(tokens: list[int], signal_shares: list[float]) -> float:
    """Signal tokens / noise tokens for a set of chunks, given each chunk's share of signal.

    Works for both modes: pass `signal_share()` values (intrinsic) or a task's
    `relevant_share` answers (task-conditioned).
    """
    signal = sum(t * s for t, s in zip(tokens, signal_shares))
    noise = sum(tokens) - signal
    return signal / noise if noise else float("inf")
