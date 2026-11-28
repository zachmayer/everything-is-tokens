test_that("a clean ranking is ok and uses all 8 letters once", {
  expect_true(is_clean_ranking(TRUE, "C,A,F,B,H,D,E,G"))
  expect_true(is_clean_ranking(TRUE, "C, A, F, B, H, D, E, G "))
  expect_false(is_clean_ranking(TRUE, "C,A,F,B,H,D,E,E"))
  expect_false(is_clean_ranking(TRUE, "C,A,F,B,H,D,E"))
  expect_false(is_clean_ranking(FALSE, "C,A,F,B,H,D,E,G"))
  expect_false(is_clean_ranking(NA, "C,A,F,B,H,D,E,G"))
})

test_that("gold rank is the gold letter's position", {
  expect_identical(gold_rank_from_raw(c("C,A,F,B,H,D,E,G", "A, B,C,D,E,F,G,H"), c("C", "H")), c(1L, 8L))
})

test_that("repeated items keep the last clean retry, else the first answer", {
  rows <- data.frame(
    item_id = c("x", "x", "x", "y", "y"),
    raw = c("x1", "x2", "x3", "y1", "y2"),
    clean_retry = c(NA, TRUE, TRUE, NA, FALSE)
  )
  picked <- pick_one_per_item(rows)
  expect_identical(picked$raw[picked$item_id == "x"], "x3")
  expect_identical(picked$raw[picked$item_id == "y"], "y1")
})
