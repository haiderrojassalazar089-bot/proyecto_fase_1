import pandas as pd


def eliminar_duplicados(df: pd.DataFrame) -> pd.DataFrame:
    df_limpio = df.drop_duplicates()
    print("Duplicados eliminados:", len(df) - len(df_limpio))
    return df_limpio


def eliminar_nulos(df: pd.DataFrame) -> pd.DataFrame:
    df_limpio = df.dropna()
    print("Filas con nulos eliminadas:", len(df) - len(df_limpio))
    return df_limpio


def limpiar_columnas(df: pd.DataFrame) -> pd.DataFrame:
    df_copy = df.copy()
    df_copy.columns = (
        df_copy.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    print("Columnas limpiadas")
    return df_copy

