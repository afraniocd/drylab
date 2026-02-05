import argparse
import logging
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path.home() / "drylab"
LOGS = BASE / "logs"
RESULTS = BASE / "results"

def setup_logging(run_id: str) -> Path:
    LOGS.mkdir(parents=True, exist_ok=True)
    logfile = LOGS / f"run_{run_id}.log"
    logging.basicConfig(
        filename=logfile,
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )
    logging.info("Início do run_id=%s", run_id)
    return logfile

def main(n: int, out: str) -> None:
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    logfile = setup_logging(run_id)

    RESULTS.mkdir(parents=True, exist_ok=True)
    out_path = RESULTS / out

    # Exemplo simples: gerar dados e salvar
    df = pd.DataFrame({
        "x": np.arange(n),
        "y": [i*i for i in range(n)]
    })

    logging.info("DataFrame criado com %d linhas", len(df))
    logging.info("Describe:\n%s", df.describe().to_string())

    df.to_csv(out_path, index=False)
    logging.info("CSV salvo em %s", out_path)

    print("OK")
    print(f"run_id: {run_id}")
    print(f"log: {logfile}")
    print(f"out: {out_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Drylab runner base (leve e reproduzível).")
    parser.add_argument("--n", type=int, default=10, help="Número de linhas (default=10).")
    parser.add_argument("--out", type=str, default="summary.csv", help="Nome do CSV em results/.")
    args = parser.parse_args()
    main(args.n, args.out)
