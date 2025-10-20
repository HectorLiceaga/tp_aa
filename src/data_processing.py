import os
import unicodedata
import zipfile
import numpy as np
import gdown
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

def download_and_extract_zip(drive_id: str, output_dir: str, zip_name: str):
    try:
        os.makedirs(output_dir, exist_ok=True)
        zip_path = os.path.join(output_dir, zip_name)
        gdown.download(id=drive_id, output=zip_path, quiet=False)
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(output_dir)
        os.remove(zip_path)
        print(f"Descarga y extracción completadas en: {output_dir}")
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

def norm_col(s):
    # ... (código de la función sin cambios)
    s = s.strip().lower().replace(" ", "_").replace("-", "_")
    s = ''.join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != 'Mn')
    return s

def add_col_year(p):
    año = os.path.splitext(os.path.basename(p))[0].split('-')[-1]
    d = pd.read_csv(p, low_memory=False) # Añadido low_memory=False para evitar warnings
    d["anio"] = int(año)
    return d

def clean_df_by_chunks(input_path, output_path, chunksize=50_000):
  """
  Limpia el dataset SNEEP en chunks para evitar problemas de memoria.
  - Elimina columnas *_id
  - Convierte fechas
  - Rellena nulos en object y numéricas
  - Guarda el resultado en formato Parquet
  """

  parquet_writer = None
  total_filas = 0
  chunk_n = 0

  for chunk in pd.read_csv(input_path, chunksize=chunksize):
      chunk_n += 1
      print(f"Procesando chunk {chunk_n}... ({len(chunk):,} filas)")

      # Eliminar columnas *_id
      cols_id = [c for c in chunk.columns if c.endswith("_id")]
      chunk = chunk.drop(columns=cols_id, errors="ignore")

      # Convertir fechas
      if "fecha_detencion" in chunk.columns:
          chunk["fecha_detencion"] = pd.to_datetime(chunk["fecha_detencion"], errors="coerce")
      if "fecha_condenado" in chunk.columns:
          chunk["fecha_condenado"] = pd.to_datetime(chunk["fecha_condenado"], errors="coerce")

      # Rellenar nulos
      obj_cols = chunk.select_dtypes("object").columns
      for c in obj_cols:
          chunk[c] = chunk[c].replace(["nan", "NaN", "None", "NULL", ""], np.nan)
          chunk[c] = chunk[c].fillna("No especificado")

      num_cols = chunk.select_dtypes(include=["float64", "int64"]).columns
      chunk[num_cols] = chunk[num_cols].fillna(0)

      # Convertir chunk a Arrow Table
      table = pa.Table.from_pandas(chunk, preserve_index=False)

      # Escribir en modo "append"
      if parquet_writer is None:
          parquet_writer = pq.ParquetWriter(output_path, table.schema, compression="snappy")
      parquet_writer.write_table(table)

      total_filas += len(chunk)

  # Cerrar el writer
  if parquet_writer:
      parquet_writer.close()

  print(f"Archivo limpio guardado en: {output_path}")