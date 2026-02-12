import pandas as pd
from limpieza import eliminar_duplicados, eliminar_nulos, limpiar_columnas


def main() -> None:
    # Cargar archivo Excel
    df: pd.DataFrame = pd.read_excel("python.xlsx")

    print("Dimensión original:", df.shape)

    # Limpiar nombres de columnas
    df = limpiar_columnas(df)

    # Eliminar duplicados
    df = eliminar_duplicados(df)

    # Eliminar nulos
    df = eliminar_nulos(df)

    print("Dimensión final:", df.shape)

    # Guardar archivo limpio
    df.to_excel("datos_limpios.xlsx", index=False)
    print("Archivo limpio guardado correctamente.")


if __name__ == "__main__":
    main()






