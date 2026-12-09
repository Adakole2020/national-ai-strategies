# Reproduce the April 2024 estimates and extend them with
# per-year effects, practical significance and robustness checks.
# Usage: Rscript analysis/01_reproduce_and_extend.R <data.csv> <out_dir> [nboots]

.libPaths(c("rlib", .libPaths()))
suppressPackageStartupMessages({
  library(dplyr); library(fect); library(gsynth); library(readr)
})

args <- commandArgs(trailingOnly = TRUE)
data_path <- ifelse(length(args) >= 1, args[1], "original/data.csv")
out_dir   <- ifelse(length(args) >= 2, args[2], "results/original")
nboots    <- ifelse(length(args) >= 3, as.integer(args[3]), 1000L)
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)

num_cols <- c("Scopus.Publications", "OpenAlex.Publications",
  "Sum.of.Deals..USD.millions.", "Sum.of.Deals.per.Capita..USD.millions.per.Billion.",
  "Sum.of.Deals.per.GDP..USD.millions.per.USD.trillions.",
  "Institutions_score", "Human.capital.and.research_score", "Infrastructure_score",
  "Market.sophistication_score", "Business.sophistication_score",
  "Knowledge.and.technology.outputs_score", "Creative.outputs_score",
  "Global.Innovation.Index_score", "Economy_Code", "Year",
  "Well.documented.AI.Strategy.", "Market.sophistication_rank", "Business.sophistication_rank")

data <- read.csv(data_path) %>%
  mutate(across(any_of(num_cols), ~ suppressWarnings(as.numeric(.x))),
         Economies = as.character(Economies))

# Donor and treated pools, as in the original notebook
donor_units <- data %>% group_by(Economies) %>%
  filter(all(Well.documented.AI.Strategy. == 0), !all(is.na(Global.Innovation.Index_score))) %>%
  summarise(across(c(Market.sophistication_rank, Business.sophistication_rank), ~ mean(.x, na.rm = TRUE))) %>%
  filter(Business.sophistication_rank <= 100, Market.sophistication_rank <= 100) %>% pull(Economies)
treatment_units <- data %>% group_by(Economies) %>%
  filter(!all(Well.documented.AI.Strategy. == 0), !all(is.na(Global.Innovation.Index_score))) %>%
  pull(Economies) %>% unique()
data <- data %>% filter(Economies %in% c(donor_units, treatment_units))
cat("donors:", length(donor_units), " treated:", length(treatment_units), "\n")

cov.var <- c("Institutions_score", "Human.capital.and.research_score", "Infrastructure_score",
  "Market.sophistication_score", "Business.sophistication_score",
  "Knowledge.and.technology.outputs_score", "Creative.outputs_score", "Global.Innovation.Index_score")
outcomes <- c("Scopus.Publications", "OpenAlex.Publications", "Sum.of.Deals..USD.millions.",
  "Sum.of.Deals.per.Capita..USD.millions.per.Billion.",
  "Sum.of.Deals.per.GDP..USD.millions.per.USD.trillions.")

run_gsynth <- function(y, d) {
  suppressMessages(gsynth(Y = y, D = "Well.documented.AI.Strategy.", X = cov.var, data = d,
    index = c("Economies", "Year"), se = TRUE, force = "two-way", CV = TRUE, r = c(0, 3),
    na.rm = TRUE, inference = "nonparametric", EM = TRUE, nboots = nboots,
    parallel = TRUE, seed = 1234))
}

# Per-period effect, counterfactual level and relative effect
period_table <- function(out, y, label) {
  att <- as.data.frame(out$est.att)
  att$period <- as.numeric(rownames(att))
  ybar <- as.data.frame(out$Y.avg)[, c("period", "treated", "counterfactual")]
  # cumulative ATT (sum of yearly effects since adoption), bootstrap CI
  cum <- tryCatch(suppressWarnings(suppressMessages(estimand(out, "att.cumu"))),
                  error = function(e) NULL)
  cum <- if (!is.null(cum)) {
    cum %>% transmute(period = event.time, CATT = estimate, cum_lower = ci.lo, cum_upper = ci.hi)
  } else tibble(period = numeric(), CATT = numeric(), cum_lower = numeric(), cum_upper = numeric())
  att %>% left_join(ybar, by = "period") %>% left_join(cum, by = "period") %>%
    mutate(outcome = y, spec = label,
           rel_effect = ATT / counterfactual,
           rel_lower = CI.lower / counterfactual, rel_upper = CI.upper / counterfactual)
}

results <- list(); diag <- list()
for (y in outcomes) {
  cat("==", y, "\n")
  # 1. Original specification (reproduction)
  out <- run_gsynth(y, data)
  results[[paste(y, "main")]] <- period_table(out, y, "main")
  png(file.path(out_dir, paste0("counterfactual_", y, ".png")), 1000, 700)
  print(plot(out, type = "counterfactual", raw = "band", main = y,
             xlab = "Years since strategy", ylab = y)); dev.off()

  # 2. Pre-trend equivalence and placebo-in-time (fect, IFE)
  f <- suppressMessages(fect(Y = y, D = "Well.documented.AI.Strategy.", X = cov.var, data = data,
    index = c("Economies", "Year"), se = TRUE, force = "two-way", method = "ife", CV = TRUE,
    r = c(0, 3), na.rm = TRUE, nboots = nboots, parallel = TRUE, seed = 1234))
  fp <- suppressMessages(fect(Y = y, D = "Well.documented.AI.Strategy.", X = cov.var, data = data,
    index = c("Economies", "Year"), se = TRUE, force = "two-way", method = "ife", CV = FALSE,
    r = f$r.cv, na.rm = TRUE, nboots = nboots, parallel = TRUE, placeboTest = TRUE,
    placebo.period = c(-3, -1), seed = 1234))
  diag[[y]] <- tibble(outcome = y, r_cv = f$r.cv,
    pretrend_F_p = tryCatch(f$test.out$f.p, error = function(e) NA),
    pretrend_equiv_p = tryCatch(f$test.out$tost.equiv.p, error = function(e) NA),
    placebo_p = tryCatch(fp$est.placebo[, "p.value"][1], error = function(e) NA),
    placebo_equiv_p = tryCatch(fp$test.out$placebo.equiv.p, error = function(e) NA))

  # 3. Robustness: alternative estimator (matrix completion)
  mc <- tryCatch(suppressMessages(fect(Y = y, D = "Well.documented.AI.Strategy.", X = cov.var,
    data = data, index = c("Economies", "Year"), se = TRUE, force = "two-way", method = "mc", nlambda = 10,
    CV = TRUE, na.rm = TRUE, nboots = nboots, parallel = TRUE, seed = 1234)), error = function(e) NULL)
  if (!is.null(mc)) {
    a <- as.data.frame(mc$est.att); a$period <- as.numeric(rownames(a))
    results[[paste(y, "mc")]] <- a %>% transmute(period, ATT, CI.lower = CI.lower, CI.upper = CI.upper,
      outcome = y, spec = "matrix_completion")
  }

  # 4. Robustness: drop the two largest research systems (China, United States)
  d2 <- data %>% filter(!Economies %in% c("China", "United States of America"))
  out2 <- tryCatch(run_gsynth(y, d2), error = function(e) NULL)
  if (!is.null(out2)) results[[paste(y, "noCNUS")]] <- period_table(out2, y, "drop_China_US")

  # 6. Robustness: drop donors that adopted AI strategies before 2023 per OECD STIP Compass
  #    (Korea 2019/20, Belgium 2019, Iceland 2021); they contaminate the control pool
  d4 <- data %>% filter(!Economies %in% c("Republic of Korea (the)", "Belgium", "Iceland"))
  out4 <- tryCatch(run_gsynth(y, d4), error = function(e) NULL)
  if (!is.null(out4)) results[[paste(y, "cleandonors")]] <- period_table(out4, y, "drop_contaminated_donors")

  # 5. Robustness: leave out the 2017 adopters (the only units observed 6+ years after treatment)
  d3 <- data %>% filter(!Economies %in% c("Canada", "China", "Finland"))
  out3 <- tryCatch(run_gsynth(y, d3), error = function(e) NULL)
  if (!is.null(out3)) results[[paste(y, "no2017")]] <- period_table(out3, y, "drop_2017_adopters")

}

write_csv(bind_rows(results[grepl(" (main|noCNUS|no2017|cleandonors)$", names(results))]), file.path(out_dir, "effects_by_period.csv"))
write_csv(bind_rows(results[grepl(" mc$", names(results))]), file.path(out_dir, "effects_matrix_completion.csv"))
write_csv(bind_rows(diag), file.path(out_dir, "diagnostics.csv"))
cat("done\n")
