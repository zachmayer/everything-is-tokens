# Read ANPI v1's archived files (pinned upstream commit) into plain data frames.
# Upstream files are data only: JSON and one Python source file parsed as text, never run.

N_CANDIDATES <- 8L
CLEAN_RANKING <- "^[A-H](\\s*,\\s*[A-H]){7}\\s*$"

read_items <- function(upstream) {
  items <- jsonlite::fromJSON(file.path(upstream, "runs", "anpaure_v1_n1000.json"))$items
  data.frame(
    item_id = items$item_id,
    domain = items$domain,
    url = items$url,
    gold_letter = LETTERS[as.integer(items$gold_idx) + 1L]
  )
}

build_script_lines <- function(upstream) readLines(file.path(upstream, "build_anpaure_index_v1.py"))

# One row per model in the MODEL_META dict of upstream's build script, lines shaped
# `"lab/model": ("Display Name", "Lab", "open", "elie_key" or None),`.
read_models <- function(upstream) {
  lines <- build_script_lines(upstream)
  pattern <- '^\\s+"([^"]+)":\\s+\\("([^"]+)",\\s*"([^"]+)",\\s*"([^"]+)",\\s*(?:"([^"]+)"|None)\\)'
  hits <- regmatches(lines, regexec(pattern, lines, perl = TRUE))
  hits <- do.call(rbind, hits[lengths(hits) == 6L])
  data.frame(
    model_id = hits[, 2L],
    name = hits[, 3L],
    lab = hits[, 4L],
    access = hits[, 5L],
    elie_key = ifelse(hits[, 6L] == "", NA_character_, hits[, 6L])
  )
}

# Upstream's TEMPLATE_BYPASS_MODELS set: endpoints that needed a raw-template workaround to stop
# reasoning, which upstream keeps out of the calibration anchors.
read_bypass_models <- function(upstream) {
  lines <- build_script_lines(upstream)
  start <- grep("^TEMPLATE_BYPASS_MODELS = \\{", lines)
  end <- start + match("}", lines[-seq_len(start)])
  gsub('^\\s+"|",?$', "", lines[(start + 1L):(end - 1L)])
}

# Anchor values, attached to each model.
# elie_bpb: Elie Bakouch's measured BPB, for upstream's anchors (open, on Elie's index, no bypass).
# oai_loss: OpenAI's published base-model loss, for the 10 published models.
# published_name: the name upstream's results file uses (Elie's label for models on his index).
add_anchor_values <- function(models, upstream) {
  elie <- jsonlite::fromJSON(file.path(upstream, "runs", "elie_pretraining_index_parsed.json"))
  on_elie <- models$elie_key %in% names(elie)
  is_anchor <- models$access == "open" & on_elie & !models$model_id %in% read_bypass_models(upstream)
  models$elie_bpb <- NA_real_
  models$elie_bpb[is_anchor] <- vapply(elie[models$elie_key[is_anchor]], `[[`, numeric(1L), "unch_bpb")
  models$published_name <- models$name
  models$published_name[on_elie] <- vapply(elie[models$elie_key[on_elie]], `[[`, "", "label")

  lines <- build_script_lines(upstream)
  start <- grep("^OAI_PUBLISHED = \\{", lines)
  end <- start + match("}", lines[-seq_len(start)])
  oai <- regmatches(lines[start:end], regexec('"([^"]+)":\\s*([0-9.]+)', lines[start:end]))
  oai <- do.call(rbind, oai[lengths(oai) == 3L])
  models$oai_loss <- as.numeric(oai[match(models$model_id, oai[, 2L]), 3L])
  models
}

# Upstream's published per-model AUC and item count, for parity checks.
read_published <- function(upstream) {
  models <- jsonlite::fromJSON(file.path(upstream, "runs", "anpaure_v1_calibrated.json"))$models
  data.frame(published_name = models$name, published_auc = models$auc, published_n = models$n_ok)
}

# Upstream's fitted rulers, to check that our refit reproduces them.
read_published_calibration <- function(upstream) {
  path <- file.path(upstream, "runs", "anpaure_v1_calibrated.json")
  calibration <- jsonlite::fromJSON(path)$meta$calibration
  list(elie = calibration$unch_bpb_elie_only, oai = calibration$oai_bpb)
}

is_clean_ranking <- function(ok, raw) {
  letters_used <- regmatches(raw, gregexpr("[A-H]", raw))
  (ok %in% TRUE) & grepl(CLEAN_RANKING, raw) & lengths(lapply(letters_used, unique)) == 8L
}

gold_rank_from_raw <- function(raw, gold_letter) {
  ranked <- strsplit(gsub("\\s", "", raw), ",", fixed = TRUE)
  mapply(match, gold_letter, ranked, USE.NAMES = FALSE)
}

# Upstream's rule for an item answered more than once: the last clean retry if there is one,
# else the first clean answer.
pick_one_per_item <- function(rows) {
  retry <- rows$clean_retry %in% TRUE
  line <- seq_len(nrow(rows))
  ordered <- rows[order(rows$item_id, !retry, ifelse(retry, -line, line)), ]
  ordered[!duplicated(ordered$item_id), ]
}

read_model_traces <- function(path, item_ids) {
  rows <- jsonlite::stream_in(file(path), verbose = FALSE)
  if (is.null(rows$clean_retry)) rows$clean_retry <- NA
  rows <- rows[rows$item_id %in% item_ids & is_clean_ranking(rows$ok, rows$raw), ]
  pick_one_per_item(rows)[, c("item_id", "raw", "gold_rank")]
}

# One row per (model, item): the gold continuation's rank (1 = ranked most likely).
read_traces <- function(upstream, items, models) {
  trace_dir <- file.path(upstream, "runs", "anpaure_v1_traces")
  per_model <- lapply(seq_len(nrow(models)), function(i) {
    path <- file.path(trace_dir, paste0(gsub("[/:]", "__", models$model_id[i]), ".jsonl"))
    if (!file.exists(path)) return(NULL)
    rows <- read_model_traces(path, items$item_id)
    rows$name <- models$name[i]
    rows
  })
  traces <- merge(do.call(rbind, per_model), items, by = "item_id")
  traces$rank <- gold_rank_from_raw(traces$raw, traces$gold_letter)
  stopifnot(identical(as.integer(traces$rank), as.integer(traces$gold_rank)))
  merge(traces[, c("name", "item_id", "domain", "url", "rank")], models[, c("name", "lab")])
}
