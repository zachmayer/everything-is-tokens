# Ranking skill per model. An item's win share is the fraction of the 7 decoys ranked below the
# real continuation; AUC is its mean, and d' its Thurstone Case V discriminability.

win_share <- function(rank, k = N_CANDIDATES) (k - rank) / (k - 1L)

d_prime <- function(auc) sqrt(2) * qnorm(auc)

# Per-model AUC and d', plus a source-URL cluster bootstrap of d' (draws x models), so that
# paired differences between models carry their covariance.
score_models <- function(traces, n_boot, seed) {
  share <- win_share(traces$rank)
  share_sum <- tapply(share, list(traces$url, traces$name), sum, default = 0)
  item_count <- tapply(share, list(traces$url, traces$name), length, default = 0)

  auc <- colSums(share_sum) / colSums(item_count)
  set.seed(seed)
  url_weights <- t(rmultinom(n_boot, size = nrow(share_sum), prob = rep(1, nrow(share_sum))))
  boot_auc <- (url_weights %*% share_sum) / (url_weights %*% item_count)
  boot_d <- d_prime(boot_auc)

  labs <- unique(traces[, c("name", "lab")])
  scores <- data.frame(
    name = names(auc),
    n_items = as.integer(colSums(item_count)),
    auc = as.numeric(auc),
    d = d_prime(as.numeric(auc)),
    d_se = apply(boot_d, 2L, sd)
  )
  scores <- merge(scores, labs, by = "name")
  list(scores = scores[order(-scores$d), ], boot_d = boot_d)
}
