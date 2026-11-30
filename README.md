# blackbox-bpb

How well open models predict text written after they were trained: cross-entropy on about 650 full-length documents first published each month, in 13 domains. Every model runs in bfloat16 on one GPU.

## Results

<!-- results:start -->
646 documents first published in 2026-11. Score: 0 = English token frequencies, 1 = perfect prediction; higher is better.

| Rank | Model | Base | Score | Cross-entropy per byte | Cost per document |
| ---: | --- | :---: | ---: | ---: | ---: |
| 1 | gemma-4-31b | ✓ | 0.853 | 0.338 | 0.24¢ |
| 2 | muse-glimmer-30b | chat | 0.849 | 0.346 | 0.22¢ |
| 3 | gemma-4-26b-a4b | ✓ | 0.846 | 0.353 | 0.09¢ |
| 4 | falcon-h1-34b-base | ✓ | 0.844 | 0.356 | 0.34¢ |
| 5 | qwen3.5-35b-a3b-base | ✓ | 0.843 | 0.359 | 0.13¢ |
| 6 | qwen3.8-27b | chat | 0.843 | 0.359 | 0.20¢ |
| 7 | ministral-3-14b-base | ✓ | 0.842 | 0.361 | 0.11¢ |
| 8 | seed-oss-36b-base | ✓ | 0.842 | 0.363 | 0.31¢ |
| 9 | nemotron-3.5-lightning-30b-a3b-base | ✓ | 0.841 | 0.365 | 0.11¢ |
| 10 | marin-32b-base | ✓ | 0.840 | 0.373 | 0.23¢ |
| 11 | olmo-3-32b | ✓ | 0.839 | 0.376 | 0.23¢ |
| 12 | granite-4.1-30b-base | ✓ | 0.839 | 0.371 | 0.21¢ |
| 13 | apertus-8b | ✓ | 0.827 | 0.401 | 0.10¢ |
| 14 | lfm2.5-24b-a2b-base | ✓ | 0.824 | 0.407 | 0.08¢ |
| 15 | gpt-oss-120b | chat | 0.822 | 0.406 | 0.12¢ |
| 16 | ling-3.0-tiny-base | ✓ | 0.821 | 0.413 | 0.11¢ |
| 17 | glm-4.7-flash | chat | 0.818 | 0.420 | 0.12¢ |

Score by domain:

| Model | biomed | code | dialogue | fiction | finance | law | math | multilingual | news | reference | science | social | specs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| gemma-4-31b | 0.866 | 0.953 | 0.786 | 0.770 | 0.833 | 0.865 | 0.930 | 0.909 | 0.778 | 0.827 | 0.881 | 0.831 | 0.855 |
| muse-glimmer-30b | 0.865 | 0.951 | 0.776 | 0.759 | 0.828 | 0.854 | 0.932 | 0.906 | 0.774 | 0.820 | 0.884 | 0.831 | 0.854 |
| gemma-4-26b-a4b | 0.860 | 0.950 | 0.779 | 0.761 | 0.827 | 0.858 | 0.926 | 0.905 | 0.771 | 0.820 | 0.874 | 0.823 | 0.845 |
| falcon-h1-34b-base | 0.860 | 0.947 | 0.771 | 0.762 | 0.824 | 0.840 | 0.933 | 0.902 | 0.770 | 0.815 | 0.879 | 0.826 | 0.845 |
| qwen3.5-35b-a3b-base | 0.862 | 0.949 | 0.765 | 0.755 | 0.822 | 0.842 | 0.933 | 0.900 | 0.765 | 0.809 | 0.879 | 0.826 | 0.847 |
| qwen3.8-27b | 0.859 | 0.955 | 0.760 | 0.753 | 0.820 | 0.837 | 0.933 | 0.899 | 0.763 | 0.804 | 0.882 | 0.826 | 0.863 |
| ministral-3-14b-base | 0.862 | 0.946 | 0.770 | 0.756 | 0.823 | 0.841 | 0.930 | 0.901 | 0.765 | 0.811 | 0.878 | 0.823 | 0.844 |
| seed-oss-36b-base | 0.858 | 0.951 | 0.770 | 0.760 | 0.823 | 0.839 | 0.930 | 0.888 | 0.765 | 0.813 | 0.875 | 0.821 | 0.849 |
| nemotron-3.5-lightning-30b-a3b-base | 0.857 | 0.945 | 0.769 | 0.756 | 0.822 | 0.841 | 0.928 | 0.897 | 0.769 | 0.816 | 0.874 | 0.821 | 0.839 |
| marin-32b-base | 0.858 | 0.938 | 0.777 | 0.763 | 0.823 | 0.845 | 0.924 | 0.876 | 0.771 | 0.819 | 0.872 | 0.820 | 0.838 |
| olmo-3-32b | 0.857 | 0.937 | 0.770 | 0.762 | 0.822 | 0.841 | 0.926 | 0.876 | 0.766 | 0.809 | 0.873 | 0.823 | 0.840 |
| granite-4.1-30b-base | 0.855 | 0.945 | 0.765 | 0.758 | 0.818 | 0.833 | 0.927 | 0.893 | 0.763 | 0.806 | 0.872 | 0.819 | 0.844 |
| apertus-8b | 0.839 | 0.936 | 0.759 | 0.747 | 0.808 | 0.824 | 0.907 | 0.896 | 0.754 | 0.800 | 0.850 | 0.805 | 0.825 |
| lfm2.5-24b-a2b-base | 0.841 | 0.924 | 0.746 | 0.731 | 0.806 | 0.819 | 0.918 | 0.893 | 0.747 | 0.800 | 0.859 | 0.807 | 0.815 |
| gpt-oss-120b | 0.854 | 0.947 | 0.721 | 0.694 | 0.802 | 0.806 | 0.928 | 0.881 | 0.736 | 0.796 | 0.873 | 0.808 | 0.836 |
| ling-3.0-tiny-base | 0.842 | 0.939 | 0.737 | 0.730 | 0.798 | 0.806 | 0.918 | 0.881 | 0.743 | 0.797 | 0.857 | 0.800 | 0.820 |
| glm-4.7-flash | 0.829 | 0.939 | 0.740 | 0.734 | 0.791 | 0.806 | 0.912 | 0.886 | 0.738 | 0.787 | 0.849 | 0.789 | 0.826 |
<!-- results:end -->

![Score against cost per document, with the Pareto frontier](outputs/results/cost_vs_score.svg)

- **Score:** for each document, 1 − (the model's cross-entropy ÷ a naive baseline's), averaged over documents. 0 is no better than predicting each token from its English frequency; 1 is perfect prediction. A document that ordinary English statistics already predict well earns a model less credit.
- **Cross-entropy:** each document's average cross-entropy per byte: a model's surprisal (natural log) summed over its own tokens of the document, divided by the document's UTF-8 bytes, so models with different tokenizers compare. Lower is better.
- **Cost per document:** GPU time for one model load plus every document, at Modal list prices, divided by the number of documents.
- **More:** [how it works](docs/method.md), [the documents](docs/documents.md), and `make help` for the commands.
