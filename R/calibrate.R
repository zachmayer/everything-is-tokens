# Map d' to log-BPB on anchors, and measure how far a whole lab sits off the line.
# Upstream's ruler: ln(BPB) = intercept + slope * (-d'). We refit it with OLS (parity) and add a
# lab random intercept, whose SD is the cross-lab error the published chart leaves out.

fit_ols <- function(anchors, bpb_column) {
  lm(log(anchors[[bpb_column]]) ~ I(-anchors$d))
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

# Each model's point estimate and 95% interval on OpenAI's base-loss scale. Models outside OpenAI
# carry their lab's unknown offset. Calibration-line uncertainty is left out, so intervals are
# if anything too narrow.
oai_scale_intervals <- function(scores, oai_fit, lab_sd_d) {
  intercept <- coef(oai_fit)[[1L]]
  slope <- coef(oai_fit)[[2L]]
  log_se <- slope * sqrt(scores$d_se^2 + (scores$lab != "OpenAI") * lab_sd_d^2)
  centre <- intercept + slope * -scores$d
  data.frame(
    name = scores$name,
    lab = scores$lab,
    oai_loss = exp(centre),
    lower = exp(centre - 1.96 * log_se),
    upper = exp(centre + 1.96 * log_se)
  )
}
