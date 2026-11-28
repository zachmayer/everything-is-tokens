test_that("win share runs from 1 (ranked first) to 0 (ranked last)", {
  expect_identical(win_share(c(1L, 8L)), c(1, 0))
})

test_that("chance AUC is d' = 0", {
  expect_identical(d_prime(0.5), 0)
})

test_that("score_models recovers AUC and is reproducible", {
  traces <- data.frame(
    name = rep(c("good", "bad"), each = 4L),
    lab = rep(c("A", "B"), each = 4L),
    url = rep(c("u1", "u1", "u2", "u3"), 2L),
    rank = c(1L, 2L, 1L, 3L, 5L, 4L, 8L, 6L)
  )
  first <- score_models(traces, n_boot = 50L, seed = 1L)
  second <- score_models(traces, n_boot = 50L, seed = 1L)
  good <- first$scores[first$scores$name == "good", ]
  expect_equal(good$auc, mean(win_share(c(1L, 2L, 1L, 3L))))
  expect_identical(first$boot_d, second$boot_d)
  expect_identical(first$scores$name, c("good", "bad"))
})
