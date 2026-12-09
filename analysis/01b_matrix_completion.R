# Matrix-completion robustness check only (same data handling as 01_reproduce_and_extend.R).
# Usage: Rscript analysis/01b_matrix_completion.R <data.csv> <out_dir> [nboots]
.libPaths(c("rlib", .libPaths()))
suppressPackageStartupMessages({library(dplyr); library(fect); library(readr)})
src <- readLines("analysis/01_reproduce_and_extend.R")
eval(parse(text = src[1:(grep("^run_gsynth <- function", src) - 1)]))
res <- list()
for (y in outcomes) {
  mc <- tryCatch(suppressMessages(fect(Y = y, D = "Well.documented.AI.Strategy.", X = cov.var,
    data = data, index = c("Economies", "Year"), se = TRUE, force = "two-way", method = "mc",
    nlambda = 10, CV = TRUE, na.rm = TRUE, nboots = nboots, parallel = TRUE, seed = 1234)),
    error = function(e) { message(y, ": ", conditionMessage(e)); NULL })
  if (!is.null(mc)) {
    a <- as.data.frame(mc$est.att); a$period <- as.numeric(rownames(a))
    res[[y]] <- a %>% transmute(period, ATT, CI.lower, CI.upper, p.value, count, outcome = y,
                                spec = "matrix_completion")
  }
}
write_csv(bind_rows(res), file.path(out_dir, "effects_matrix_completion.csv"))
cat("done\n")
