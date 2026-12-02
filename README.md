# KB Whisper - Lokal installation och transkriberingspipeline

Detta repository dokumenterar en lokal installation av **KB Whisper** (via `faster-whisper` / CTranslate2) samt det Python-skript som anvants for att transkribera ljudfiler.

## Systemkrav och miljo
* **Operativsystem:** Windows 11
* **Python-miljo (Conda):** `secure_whisper_env` (Python 3.10.19)
* **Hardvara:** NVIDIA GeForce RTX 5060 Laptop GPU
* **Lokala CUDA/cuDNN-bibliotek (exkluderade via `.gitignore`):** cublas64_12.dll, cublasLt64_12.dll, nvblas64_12.dll
* **Modell:** KBLab/kb-whisper-large-ct2 `device="cuda"`, `compute_type="float16"` 

## Installation
1. Skapa och aktivera Conda-miljon:
   ```powershell
   conda create -n secure_whisper_env python=3.11
   conda activate secure_whisper_env
   ```
2. Installera Python-beroenden:
   ```powershell
   pip install -r requirements.txt
   ```
3. *(Vid GPU-korning pa Windows)* Placera nodvandiga NVIDIA cuDNN/cuBLAS `.dll`-filer i skriptmappen eller i systemets `PATH`.

## Korning och dokumenterade kommandon
1. Uppdatera sokvagarna (`[SOKVAG]`) i `scripts/ny_pipeline.py` sa att de pekar pa dina lokala mappar for ljudfiler och utdata.
2. Kor transkriberingspipelinen:
   ```powershell
   python scripts/ny_pipeline.py
   ```

### Utdrag ur korhistorik (anonymiserat)
```powershell
conda activate secure_whisper_env
python scripts/ny_pipeline.py
```

## Mappstruktur i detta repository
```text
.
|-- README.md
|-- .gitignore
|-- requirements.txt
+-- scripts/
    +-- ny_pipeline.py
```
