# blackbox-bpb

How well open models predict text written after they were trained: cross-entropy on about 650 full-length documents first published each month, in 13 domains. Every model runs in bfloat16 on one GPU.

## Results

<!-- results:start -->
646 documents first published in 2026-11. Cross-entropy per byte; lower is better.

| Rank | Model | Base | Cross-entropy | Cost per document |
| ---: | --- | :---: | ---: | ---: |
| 1 | gemma-4-31b | ✓ | 0.338 | 0.24¢ |
| 2 | muse-glimmer-30b | chat | 0.346 | 0.22¢ |
| 3 | gemma-4-26b-a4b | ✓ | 0.353 | 0.09¢ |
| 4 | falcon-h1-34b-base | ✓ | 0.356 | 0.34¢ |
| 5 | qwen3.8-27b | chat | 0.359 | 0.20¢ |
| 6 | qwen3.5-35b-a3b-base | ✓ | 0.359 | 0.13¢ |
| 7 | ministral-3-14b-base | ✓ | 0.361 | 0.11¢ |
| 8 | seed-oss-36b-base | ✓ | 0.363 | 0.31¢ |
| 9 | nemotron-3.5-lightning-30b-a3b-base | ✓ | 0.365 | 0.11¢ |
| 10 | granite-4.1-30b-base | ✓ | 0.371 | 0.21¢ |
| 11 | marin-32b-base | ✓ | 0.373 | 0.23¢ |
| 12 | olmo-3-32b | ✓ | 0.376 | 0.23¢ |
| 13 | apertus-8b | ✓ | 0.401 | 0.10¢ |
| 14 | gpt-oss-120b | chat | 0.406 | 0.12¢ |
| 15 | lfm2.5-24b-a2b-base | ✓ | 0.407 | 0.08¢ |
| 16 | ling-3.0-tiny-base | ✓ | 0.413 | 0.11¢ |
| 17 | glm-4.7-flash | chat | 0.420 | 0.12¢ |

Cross-entropy by domain:

| Model | biomed | code | dialogue | fiction | finance | law | math | multilingual | news | reference | science | social | specs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| gemma-4-31b | 0.299 | 0.162 | 0.385 | 0.510 | 0.328 | 0.266 | 0.291 | 0.374 | 0.396 | 0.353 | 0.348 | 0.342 | 0.343 |
| muse-glimmer-30b | 0.299 | 0.168 | 0.402 | 0.533 | 0.337 | 0.288 | 0.283 | 0.390 | 0.404 | 0.367 | 0.338 | 0.341 | 0.347 |
| gemma-4-26b-a4b | 0.312 | 0.171 | 0.397 | 0.529 | 0.340 | 0.279 | 0.307 | 0.393 | 0.410 | 0.368 | 0.367 | 0.358 | 0.368 |
| falcon-h1-34b-base | 0.311 | 0.179 | 0.410 | 0.527 | 0.347 | 0.315 | 0.278 | 0.409 | 0.411 | 0.379 | 0.351 | 0.351 | 0.368 |
| qwen3.8-27b | 0.314 | 0.155 | 0.431 | 0.548 | 0.353 | 0.321 | 0.281 | 0.417 | 0.423 | 0.401 | 0.343 | 0.351 | 0.327 |
| qwen3.5-35b-a3b-base | 0.307 | 0.175 | 0.422 | 0.543 | 0.349 | 0.311 | 0.280 | 0.411 | 0.421 | 0.390 | 0.350 | 0.350 | 0.362 |
| ministral-3-14b-base | 0.308 | 0.184 | 0.414 | 0.542 | 0.348 | 0.314 | 0.290 | 0.408 | 0.420 | 0.388 | 0.355 | 0.357 | 0.371 |
| seed-oss-36b-base | 0.315 | 0.168 | 0.412 | 0.531 | 0.347 | 0.317 | 0.290 | 0.456 | 0.419 | 0.382 | 0.364 | 0.361 | 0.359 |
| nemotron-3.5-lightning-30b-a3b-base | 0.318 | 0.188 | 0.414 | 0.540 | 0.350 | 0.313 | 0.301 | 0.425 | 0.414 | 0.376 | 0.366 | 0.361 | 0.382 |
| granite-4.1-30b-base | 0.323 | 0.188 | 0.422 | 0.536 | 0.357 | 0.328 | 0.304 | 0.442 | 0.423 | 0.397 | 0.372 | 0.366 | 0.369 |
| marin-32b-base | 0.317 | 0.213 | 0.400 | 0.525 | 0.348 | 0.305 | 0.318 | 0.523 | 0.409 | 0.371 | 0.374 | 0.366 | 0.386 |
| olmo-3-32b | 0.319 | 0.215 | 0.413 | 0.528 | 0.351 | 0.313 | 0.307 | 0.518 | 0.418 | 0.392 | 0.370 | 0.359 | 0.381 |
| apertus-8b | 0.359 | 0.218 | 0.432 | 0.561 | 0.377 | 0.347 | 0.390 | 0.431 | 0.439 | 0.411 | 0.437 | 0.398 | 0.416 |
| gpt-oss-120b | 0.324 | 0.182 | 0.502 | 0.684 | 0.389 | 0.383 | 0.298 | 0.492 | 0.471 | 0.417 | 0.370 | 0.386 | 0.388 |
| lfm2.5-24b-a2b-base | 0.353 | 0.260 | 0.456 | 0.597 | 0.382 | 0.357 | 0.344 | 0.445 | 0.453 | 0.408 | 0.411 | 0.392 | 0.442 |
| ling-3.0-tiny-base | 0.353 | 0.208 | 0.473 | 0.599 | 0.397 | 0.382 | 0.343 | 0.489 | 0.460 | 0.416 | 0.417 | 0.405 | 0.428 |
| glm-4.7-flash | 0.382 | 0.208 | 0.467 | 0.588 | 0.413 | 0.382 | 0.368 | 0.467 | 0.468 | 0.436 | 0.439 | 0.428 | 0.413 |
<!-- results:end -->

![Cross-entropy against cost per document, with the Pareto frontier](outputs/results/cost_vs_cross_entropy.svg)

- **Cross-entropy:** each document's average cross-entropy per byte: a model's surprisal (natural log) summed over its own tokens of the document, divided by the document's UTF-8 bytes, so models with different tokenizers compare. Lower is better. A model's score is the mean over documents, each counted once whatever its length.
- **Cost per document:** GPU time for one model load plus every document, at Modal list prices, divided by the number of documents.
- **More:** [how it works](docs/method.md), [the documents](docs/documents.md), and `make help` for the commands.
