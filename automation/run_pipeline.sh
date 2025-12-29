#!/usr/bin/env bash
set -euo pipefail

# Always run relative to project root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

PYTHON_BIN="${PYTHON_BIN:-python3}"
ETL_SCRIPT="${PROJECT_ROOT}/etl/churn_etl.py"

LOG_DIR="${PROJECT_ROOT}/logs"
mkdir -p "${LOG_DIR}"

TS="$(date +"%Y-%m-%d_%H-%M-%S")"
LOG_FILE="${LOG_DIR}/pipeline_${TS}.log"

echo "=== START ${TS} ===" | tee -a "${LOG_FILE}"
echo "Project: ${PROJECT_ROOT}" | tee -a "${LOG_FILE}"
echo "Python: $(${PYTHON_BIN} --version 2>&1)" | tee -a "${LOG_FILE}"

# Input check
RAW="${PROJECT_ROOT}/data/raw/customer_churn_raw.csv"
if [[ ! -f "${RAW}" ]]; then
  echo "ERROR: Missing raw file: ${RAW}" | tee -a "${LOG_FILE}"
  exit 1
fi

# Run ETL
echo "Running ETL..." | tee -a "${LOG_FILE}"
"${PYTHON_BIN}" "${ETL_SCRIPT}" 2>&1 | tee -a "${LOG_FILE}"

# Output checks
OUT1="${PROJECT_ROOT}/data/processed/churn_analytics.csv"
OUT2="${PROJECT_ROOT}/data/processed/kpi_summary.csv"

if [[ ! -s "${OUT1}" || ! -s "${OUT2}" ]]; then
  echo "ERROR: Missing/empty outputs." | tee -a "${LOG_FILE}"
  echo "Expected: ${OUT1}" | tee -a "${LOG_FILE}"
  echo "Expected: ${OUT2}" | tee -a "${LOG_FILE}"
  exit 1
fi

# "Last refresh" marker for Tableau
echo "last_refresh" > "${PROJECT_ROOT}/data/processed/last_refresh.csv"
echo "${TS}" >> "${PROJECT_ROOT}/data/processed/last_refresh.csv"

echo "Outputs OK:" | tee -a "${LOG_FILE}"
ls -lh "${OUT1}" "${OUT2}" "${PROJECT_ROOT}/data/processed/last_refresh.csv" | tee -a "${LOG_FILE}"
echo "=== END ${TS} ===" | tee -a "${LOG_FILE}"
