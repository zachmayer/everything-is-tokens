test_that("a lab offset only widens cross-lab comparisons", {
  scores <- data.frame(name = c("a", "b", "c"), lab = c("L1", "L1", "L2"), d = c(1.2, 1.0, 1.0))
  boot_d <- matrix(rnorm(3000L, sd = 0.01), ncol = 3L, dimnames = list(NULL, scores$name))
  pairs <- pair_probabilities(scores, boot_d, lab_sd_d = 0.2)
  same_lab <- pairs[pairs$model_a == "a" & pairs$model_b == "b", ]
  cross_lab <- pairs[pairs$model_a == "a" & pairs$model_b == "c", ]
  expect_identical(same_lab$p_with_lab, same_lab$p_sampling_only)
  expect_lt(cross_lab$p_with_lab, cross_lab$p_sampling_only)
  expect_gt(cross_lab$p_with_lab, 0.5)
})

test_that("OLS ruler recovers a known line", {
  anchors <- data.frame(d = c(0.5, 1, 1.5, 2), lab = c("a", "b", "c", "d"))
  anchors$bpb <- exp(-0.4 + 0.35 * -anchors$d)
  fit <- fit_ols(anchors, "bpb")
  expect_equal(unname(coef(fit)), c(-0.4, 0.35))
  expect_equal(lolo_pct_error(anchors, "bpb"), 0)
})
