import numpy as np

import engine


def test_predict_one_preserves_all_model_votes():
    values = [5.1, 3.5, 1.4, 0.2]
    result = engine.predict_one(values)

    assert result["model"] == engine.DEFAULT_MODEL
    assert result["agreement"]["total"] == len(engine.MODEL_SPECS)
    assert set(result["agreement"]["models"]) == set(engine.MODEL_SPECS)

    x = np.asarray([values], dtype=float)
    for model_id, candidate in engine.load()["models"].items():
        probabilities = candidate.predict_proba(x)[0]
        class_id = int(np.argmax(probabilities))
        vote = result["agreement"]["models"][model_id]
        assert vote["prediction"] == engine.SPECIES[class_id]
        assert vote["confidence"] == round(float(probabilities[class_id]), 4)
