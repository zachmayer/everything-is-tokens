linters <- lintr::linters_with_defaults(
  lintr::line_length_linter(110),
  # UPPER_SNAKE marks constants.
  lintr::object_name_linter(styles = c("snake_case", "SNAKE_CASE", "symbols")),
  # Scripts share functions through source(), which this linter can't follow; tests catch real
  # undefined names.
  object_usage_linter = NULL
)
encoding <- "UTF-8"
