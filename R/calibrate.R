# Map d' to log-BPB on anchors, and measure how far a whole lab sits off the line.
# Upstream's ruler: ln(BPB) = intercept + slope * (-d'). We refit it with OLS (parity) and add a
# lab random intercept, whose SD is the cross-lab error the published chart leaves out.

fit_ols <- function(anchors, value_column) {
  lm(log_value ~ neg_d, data = data.frame(log_value = log(anchors[[value_column]]), neg_d = -anchors$d))
}

fit_lab_effect <- function(anchors, bpb_column) {
  anchors$log_bpb <- log(anchors[[bpb_column]])
  anchors$neg_d <- -anchors$d
  lme4::lmer(log_bpb ~ neg_d + (1 | lab), data = anchors, REML = TRUE)
}

lab_sd <- function(fit) {
  vc <- as.data.frame(lme4::VarCorr(fit))
  vc$sdcor[vc$grp == "lab"]
}

# Leave-one-lab-out mean absolute % error of OLS predictions, upstream's headline cross-lab check.
lolo_pct_error <- function(anchors, bpb_column) {
  errors <- unlist(lapply(unique(anchors$lab), function(held_out) {
    fit <- fit_ols(anchors[anchors$lab != held_out, ], bpb_column)
    test <- anchors[anchors$lab == held_out, ]
    predicted <- exp(coef(fit)[[1L]] + coef(fit)[[2L]] * -test$d)
    abs(predicted / test[[bpb_column]] - 1)
  }))
  100 * mean(errors)
}

# P(model a has lower true BPB than model b). The sampling term comes from the paired bootstrap;
# a cross-lab pair adds both labs' independent offsets, each with SD lab_sd_d in d' units.
pair_probabilities <- function(scores, boot_d, lab_sd_d) {
  pairs <- t(combn(scores$name, 2L))
  a <- match(pairs[, 1L], scores$name)
  b <- match(pairs[, 2L], scores$name)
  delta <- scores$d[a] - scores$d[b]
  sampling_var <- apply(boot_d[, pairs[, 1L], drop = FALSE] - boot_d[, pairs[, 2L], drop = FALSE],
                        2L, var)
  cross_lab <- scores$lab[a] != scores$lab[b]
  data.frame(
    model_a = pairs[, 1L],
    model_b = pairs[, 2L],
    cross_lab = cross_lab,
    delta_d = delta,
    p_sampling_only = pnorm(delta / sqrt(sampling_var)),
    p_with_lab = pnorm(delta / sqrt(sampling_var + cross_lab * 2 * lab_sd_d^2))
  )
}

# Each model's estimate and 95% interval on a ruler's scale. In log units the interval adds the
# model's sampling noise, its lab's unknown offset (except for the home lab, whose own models drew
# the line), and the line's fit uncertainty, which grows with distance from the anchors.
scale_intervals <- function(scores, fit, lab_sd_d, home_lab = character(0L)) {
  line <- predict(fit, newdata = data.frame(neg_d = -scores$d), se.fit = TRUE)
  slope <- coef(fit)[["neg_d"]]
  offset_var <- (!scores$lab %in% home_lab) * lab_sd_d^2
  log_se <- sqrt(slope^2 * (scores$d_se^2 + offset_var) + line$se.fit^2)
  data.frame(
    name = scores$name,
    lab = scores$lab,
    estimate = exp(line$fit),
    lower = exp(line$fit - 1.96 * log_se),
    upper = exp(line$fit + 1.96 * log_se)
  )
}
