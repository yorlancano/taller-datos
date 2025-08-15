import pandas as pd
import re
import numpy as np

CSV_PATH = "C:/Users/Usuario/source/repos/taller-analisis-datos/taller-parte-2/nba.csv" 

def parse_height_to_inches(h):
    if pd.isna(h):
        return np.nan
    nums = re.findall(r"\d+", str(h))
    if len(nums) >= 2:
        feet = int(nums[0])
        inches = int(nums[1])
        return feet * 12 + inches
    else:
        return np.nan

def main():
    df = pd.read_csv(CSV_PATH)

    if 'Salary' in df.columns:
        df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')
    if 'Age' in df.columns:
        df['Age'] = pd.to_numeric(df['Age'], errors='coerce')

    print( " Filas y columnas ")
    filas, columnas = df.shape
    print(f"{filas} filas x {columnas} columnas\n")

    print( " Nombres de las columnas ")
    print(df.columns.tolist(), "\n")

    print( " Valores nulos por columna ")
    nulos_por_columna = df.isnull().sum()
    print(nulos_por_columna.to_string(), "\n")

    print(" Porcentaje de valores nulos por columna")
    porcentaje_nulos = (df.isnull().mean() * 100).round(2)
    print(porcentaje_nulos.to_string(), "\n")

    print("¿Cuántos jugadores tienen salario conocido?")
    jugadores_salario_conocido = df['Salary'].notnull().sum() if 'Salary' in df.columns else 0
    print(jugadores_salario_conocido, "\n")

    print( " Filtra jugadores con posición 'SG' y salario > 5,000,000 ===")
    pos_col = 'Position'
    sal_col = 'Salary'
    if pos_col in df.columns and sal_col in df.columns:
        mask_sg = df[pos_col].fillna("").astype(str).str.upper().str.contains(r"\bSG\b", regex=True)
        mask_sal = df[sal_col] > 5_000_000
        sg_mas_5m = df[mask_sg & mask_sal]
        print(f"Encontrados: {len(sg_mas_5m)} jugadores\n")
        if not sg_mas_5m.empty:
            print(sg_mas_5m[['Name','Team','Position','Salary']].to_string(index=False))
    else:
        print("Las columnas 'Position' y/o 'Salary' no existen.\n")

    print("\n=== 7) Altura promedio en pulgadas (conversión desde formato '6-2') ===")
    if 'Height' in df.columns:
        alturas_in = df['Height'].dropna().apply(parse_height_to_inches)
        altura_promedio = alturas_in.mean()
        if not np.isnan(altura_promedio):
            print(f"Altura promedio: {round(altura_promedio, 2)} pulgadas")
        else:
            print("No se pudo calcular la altura promedio (falta o formato distinto).")
    else:
        print("La columna 'Height' no existe.")
    print()

    print( " Jugador más joven y más viejo ")
    if 'Age' in df.columns and 'Name' in df.columns:
        df_age = df[df['Age'].notnull()]
        if not df_age.empty:
            idx_min = df_age['Age'].idxmin()
            idx_max = df_age['Age'].idxmax()
            joven = df.loc[idx_min]
            viejo = df.loc[idx_max]
            print(f"Más joven: {joven.get('Name')} — Edad: {joven.get('Age')}")
            print(f"Más viejo : {viejo.get('Name')} — Edad: {viejo.get('Age')}")
        else:
            print("No hay datos válidos de 'Age'.")
    else:
        print("Falta la columna 'Age' o 'Name'.")
    print()

    print( " Llenar nulos de 'College' con 'Unknown' y contar cuántos había antes")
    if 'College' in df.columns:
        college_nulos_antes = df['College'].isnull().sum()
        print(f"Nulos antes: {college_nulos_antes}")
        df['College'] = df['College'].fillna("Unknown")
    else:
        print("La columna 'College' no existe.")
    print()

    print( "Top 5 jugadores mejor pagados")
    if 'Salary' in df.columns:
        top_5 = df.sort_values(by='Salary', ascending=False).head(5)
        cols_show = [c for c in ['Name','Team','Position','Salary'] if c in top_5.columns]
        print(top_5[cols_show].to_string(index=False))
    else:
        print("La columna 'Salary' no existe.")


if __name__ == "__main__":
    main()
