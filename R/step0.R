# Step 0: refit ANPI v1's archived rankings, adding the cross-lab error its chart leaves out.
# Usage: Rscript R/step0.R <upstream checkout> <output dir>

source("R/load.R")
source("R/score.R")
source("R/calibrate.R")

N_BOOT <- 4000L
SEED <- 20261128L

# The 11 models in the chart Elie Bakouch posted (x.com/eliebakouch/status/2126436852962144594).
CHART_MODELS <- c(
  "Gemini 3.1 Pro", "Claude Fable 5", "Claude Fable 5.1", "GPT-6.1 Sol", "GPT-6 Astra",
  "Claude Opus 5.5", "Gemini 4 Neon", "GPT-6.2 Astra", "Gemini 4 Argon", "Gemini 4 Carbon",
  "Claude Fable 5.2"
)

check_parity <- function(scores, published, elie_ols, oai_ols, published_calibration, anchors) {
  joined <- merge(scores, published, by = "published_name", all.x = TRUE)
  stopifnot(
    !anyNA(joined$published_auc),
    nrow(anchors) == 14L,
    sum(!is.na(scores$oai_loss)) == 10L,
    all(joined$n_items == joined$published_n),
    max(abs(joined$auc - joined$published_auc)) < 1e-4,
    abs(coef(elie_ols)[[2L]] - published_calibration$elie$slope) < 1e-3,
    abs(coef(elie_ols)[[1L]] - published_calibration$elie$intercept) < 1e-3,
    abs(coef(oai_ols)[[2L]] - published_calibration$oai$slope) < 1e-3,
    abs(coef(oai_ols)[[1L]] - published_calibration$oai$intercept) < 1e-3,
    abs(lolo_pct_error(anchors, "elie_bpb") - published_calibration$elie$lolo_pct) < 0.01
  )
}

decisive_count <- function(p) sum(pmax(p, 1 - p) >= 0.95)

FOCUS_LABS <- c("Anthropic", "Google", "OpenAI")

# Estimate and 95% interval per model on one ruler's scale; crosses mark the anchors' measured
# values. Left of the dashed line (the best anchor) every estimate is an extrapolation.
plot_models <- function(intervals, anchor_values, scale, path, height) {
  intervals$label <- sprintf("%s (%s)", intervals$name, intervals$lab)
  intervals$label <- factor(intervals$label, levels = intervals$label[order(-intervals$estimate)])
  intervals$lab_group <- ifelse(intervals$lab %in% FOCUS_LABS, intervals$lab, "Other labs")
  intervals$anchor <- anchor_values[match(intervals$name, names(anchor_values))]
  chart <- ggplot2::ggplot(intervals, ggplot2::aes(estimate, label, colour = lab_group)) +
    ggplot2::geom_vline(xintercept = min(anchor_values), linetype = "dashed", colour = "grey50") +
    ggplot2::geom_pointrange(ggplot2::aes(xmin = lower, xmax = upper), size = 0.25) +
    ggplot2::geom_point(ggplot2::aes(x = anchor), shape = 4, size = 2.5, colour = "black",
                        na.rm = TRUE) +
    ggplot2::scale_colour_manual(values = c(
      Anthropic = "#c96a4a", Google = "#2e8b57", OpenAI = "#222222", `Other labs` = "#8a8f98"
    )) +
    ggplot2::labs(
      title = scale$title,
      subtitle = paste0("From black-box rankings (ANPI v1, refit).\n",
                        "Bars: 95% interval incl. lab offset and calibration-line uncertainty.\n",
                        sprintf("Crosses: %s. Dashed: best anchor.", scale$anchors)),
      caption = sprintf("Data: github.com/anpaure/pretraining-index @ %s. Code: zachmayer/blackbox-bpb.",
                        substr(Sys.getenv("UPSTREAM_SHA", "unknown"), 1L, 7L)),
      x = scale$axis,
      y = NULL, colour = NULL
    ) +
    ggplot2::scale_x_continuous(breaks = scale$breaks, expand = ggplot2::expansion(mult = 0.005)) +
    ggplot2::theme_minimal() +
    ggplot2::theme(legend.position = "top", plot.title.position = "plot",
                   plot.caption.position = "plot")
  ggplot2::ggsave(path, chart, width = 8, height = height, dpi = 150)
}

OAI_SCALE <- list(
  title = "Estimated base-model log loss, OpenAI's scale",
  axis = "Estimated log loss per token, OpenAI's scale (lower is better)",
  anchors = "OpenAI's published values",
  breaks = seq(0.70, 1.05, by = 0.02)
)

BPB_SCALE <- list(
  title = "Estimated bits per byte, Elie Bakouch's scale",
  axis = "Estimated bits per byte, Elie Bakouch's Uncheatable Eval scale (lower is better)",
  anchors = "Elie's measured BPB for the 14 open anchors",
  breaks = seq(0.20, 0.80, by = 0.02)
)

run_subset <- function(traces, models, published, label, out_dir, published_calibration = NULL) {
  dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)
  scored <- score_models(traces, N_BOOT, SEED)
  anchor_values <- models[, c("name", "published_name", "elie_bpb", "oai_loss")]
  scores <- merge(scored$scores, anchor_values, by = "name", all.x = TRUE)
  scores <- scores[order(-scores$d), ]

  anchors <- scores[!is.na(scores$elie_bpb), ]
  elie_ols <- fit_ols(anchors, "elie_bpb")
  elie_mixed <- fit_lab_effect(anchors, "elie_bpb")
  oai_ols <- fit_ols(scores[!is.na(scores$oai_loss), ], "oai_loss")
  if (!is.null(published_calibration)) {
    check_parity(scores, published, elie_ols, oai_ols, published_calibration, anchors)
  }

  sd_log <- lab_sd(elie_mixed)
  sd_d <- sd_log / lme4::fixef(elie_mixed)[["neg_d"]]
  # .sig01 is lme4's name for the first random-effect SD, here the lab offset.
  sd_log_ci <- confint(elie_mixed, parm = ".sig01", method = "profile", quiet = TRUE)

  chart <- scores[scores$name %in% CHART_MODELS, ]
  pairs <- pair_probabilities(chart, scored$boot_d, sd_d)
  intervals <- scale_intervals(chart, oai_ols, sd_d, home_lab = "OpenAI")
  all_intervals <- scale_intervals(scores, oai_ols, sd_d, home_lab = "OpenAI")
  all_bpb <- scale_intervals(scores, elie_ols, sd_d)
  published_oai <- setNames(scores$oai_loss, scores$name)[!is.na(scores$oai_loss)]
  measured_bpb <- setNames(scores$elie_bpb, scores$name)[!is.na(scores$elie_bpb)]

  write.csv(scores, file.path(out_dir, "scores.csv"), row.names = FALSE)
  write.csv(pairs, file.path(out_dir, "chart_pairs.csv"), row.names = FALSE)
  write.csv(intervals, file.path(out_dir, "chart_intervals.csv"), row.names = FALSE)
  write.csv(all_intervals, file.path(out_dir, "all_intervals.csv"), row.names = FALSE)
  write.csv(all_bpb, file.path(out_dir, "all_bpb.csv"), row.names = FALSE)
  plot_models(intervals, published_oai, OAI_SCALE, file.path(out_dir, "chart_intervals.png"), height = 4.5)
  plot_models(all_intervals, published_oai, OAI_SCALE, file.path(out_dir, "all_models.png"), height = 16)
  plot_models(all_bpb, measured_bpb, BPB_SCALE, file.path(out_dir, "all_models_bpb.png"), height = 16)

  c(
    sprintf("## %s", label),
    "",
    sprintf("- Models: %d; items: %d.", nrow(scores), length(unique(traces$item_id))),
    sprintf("- Elie anchors: %d models, %d labs. OLS slope %.4f, intercept %.4f; LOLO error %.2f%%.",
            nrow(anchors), length(unique(anchors$lab)), coef(elie_ols)[[2L]],
            coef(elie_ols)[[1L]], lolo_pct_error(anchors, "elie_bpb")),
    sprintf("- Lab offset SD: %.4f log-BPB (95%% CI %.4f to %.4f), i.e. %.3f in d' units.",
            sd_log, sd_log_ci[1L], sd_log_ci[2L], sd_d),
    sprintf("- Within-lab residual SD: %.4f log-BPB.", sigma(elie_mixed)),
    sprintf("- OpenAI ruler: slope %.4f, intercept %.4f (10 published models).",
            coef(oai_ols)[[2L]], coef(oai_ols)[[1L]]),
    sprintf("- Chart pairs: %d (%d cross-lab). Ordered at 95%%: %d from sampling alone, %d with lab offset.",
            nrow(pairs), sum(pairs$cross_lab), decisive_count(pairs$p_sampling_only),
            decisive_count(pairs$p_with_lab)),
    sprintf("- Cross-lab pairs ordered at 95%%: %d from sampling alone, %d with lab offset.",
            decisive_count(pairs$p_sampling_only[pairs$cross_lab]),
            decisive_count(pairs$p_with_lab[pairs$cross_lab])),
    "",
    "| Model | Lab | d' | OpenAI-scale loss | 95% interval |",
    "| --- | --- | ---: | ---: | --- |",
    sprintf("| %s | %s | %.3f | %.3f | %.3f to %.3f |", intervals$name, intervals$lab, chart$d,
            intervals$estimate, intervals$lower, intervals$upper),
    ""
  )
}

main <- function(args) {
  upstream <- args[[1L]]
  out_dir <- args[[2L]]
  items <- read_items(upstream)
  models <- add_anchor_values(read_models(upstream), upstream)
  published <- read_published(upstream)
  traces <- read_traces(upstream, items, models)

  summary <- c(
    "# Step 0 results",
    "",
    sprintf("Upstream: anpaure/pretraining-index at %s. Bootstrap: %d source-URL resamples, seed %d.",
            Sys.getenv("UPSTREAM_SHA", "unknown"), N_BOOT, SEED),
    "",
    run_subset(traces, models, published, "All domains (parity-checked against upstream)",
               file.path(out_dir, "all"), read_published_calibration(upstream)),
    run_subset(traces[traces$domain != "code", ], models, published, "Prose only (code items dropped)",
               file.path(out_dir, "prose"))
  )
  writeLines(summary, file.path(out_dir, "summary.md"))
  writeLines(capture.output(sessionInfo()), file.path(out_dir, "session_info.txt"))
}

main(commandArgs(trailingOnly = TRUE))
