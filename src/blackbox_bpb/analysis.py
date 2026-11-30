"""From token log-probs to a document's cross-entropy."""


def cross_entropy(text: str, logprobs: list[float]) -> float:
    """The document's average cross-entropy per UTF-8 byte (natural log): surprisal summed over the
    model's tokens, which is -ln p(document) as the model's own tokenizer splits it, divided by the
    document's bytes, which every model shares."""
    return -sum(logprobs) / len(text.encode("utf-8"))
