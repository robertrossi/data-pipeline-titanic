import pandas as pd
import argparse
from cleaning import clean_data

def run_pipeline(input_path: str, output_path: str):
    df = pd.read_csv(input_path)
    df_clean = clean_data(df)
    df_clean.to_csv(output_path, index=False)

    print(f"Arquivo salvo em: {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True, help="Caminho do arquivo de entrada")
    parser.add_argument("--output", required=True, help="Caminho do arquivo de saída")

    args = parser.parse_args()

    run_pipeline(args.input, args.output)