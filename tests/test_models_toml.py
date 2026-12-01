"""The checked-in models.toml must match its calibrations: run `make calibrate` after adding a model
or changing its revision, GPU or trust_remote_code."""

import json

from everything_is_tokens.inputs import CALIBRATIONS, MODELS, parse_models


def test_every_model_starts_from_its_best_calibrated_token() -> None:
    for model in parse_models(MODELS.read_text()):
        path = CALIBRATIONS / f"{model.name}.json"
        assert path.exists(), f"{model.name}: no {path}; run make calibrate"
        calibration = json.loads(path.read_text())
        for key in ("hf", "revision", "gpu", "trust_remote_code"):
            assert calibration[key] == getattr(model, key), f"{model.name}: {key} differs from {path}"
        assert "weights_committed" in calibration, f"{model.name}: {path} has no weights_committed"
        best = min(calibration["candidates"], key=lambda candidate: candidate["nats"])
        assert model.start_token == best["token"], f"{model.name}: {path} picks {best['token']!r}"
