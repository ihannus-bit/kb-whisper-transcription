import os
import datetime
import sys
from faster_whisper import WhisperModel

# --- KONFIGURATION ---
BASE_DIR = r"[SOKVAG]"
INPUT_DIR = os.path.join(BASE_DIR, "input")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
WHISPER_PATH = os.path.join(BASE_DIR, "models", "kb-whisper-large-ct2")

DEVICE = "cuda"
COMPUTE_TYPE = "float16"

def format_timestamp(seconds):
    return str(datetime.timedelta(seconds=int(seconds)))

def main():
    print("\n--- STARTAR 'RAW CAPTURE' TRANSKRIBERING (v10.0) ---")
    print("Strategi: Alla säkerhetsfilter avstängda. Maximal upptagning.")

    # 1. LADDA MODELLEN
    print(f"\n[*] Laddar KB-Whisper...")
    try:
        model = WhisperModel(WHISPER_PATH, device=DEVICE, compute_type=COMPUTE_TYPE)
        print("    > Modell laddad.")
    except Exception as e:
        print(f"    > KRITISKT FEL: Kunde inte ladda modellen: {e}")
        return

    # 2. BEARBETA FILER
    files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(('.mp3', '.wav', '.m4a', '.flac', '.mp4'))]
    
    if not files:
        print(f"[!] Inga filer hittades i {INPUT_DIR}")
        return

    for filename in files:
        filepath = os.path.join(INPUT_DIR, filename)
        print(f"\n>>> Bearbetar: {filename}")
        
        context_prompt = (
            "Detta är en transkribering av en intervju på svenska. "
            "Samtalet är informellt och innehåller många korta bekräftelser "
            "som mm, mhm, ja, a, precis, okej, jaha."
        )

        segments, _ = model.transcribe(
            filepath, 
            language="sv",
            initial_prompt=context_prompt,
            
            # 1. Stäng av tystnadsfiltret helt
            vad_filter=False,
            
            # 2. Sök brett efter alternativ
            beam_size=5,
            
            # 3. Låt modellen vara "kreativ" om den är osäker
            temperature=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
            
            # 4. Stäng av filtren som kastar bort "osäker" text.
            no_speech_threshold=None,  # Skriv även om du tror det är tystnad
            log_prob_threshold=None,   # Skriv även om du är osäker på ordet
            
            # 5. Vi behåller repetitions-skyddet
            compression_ratio_threshold=2.4,

            # 6. Nollställ minnet mellan meningar för att undvika följdfel
            condition_on_previous_text=False
        )

        out_path = os.path.join(OUTPUT_DIR, filename + ".txt")
        
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(f"FIL: {filename}\n")
            f.write(f"INSTÄLLNING: RAW CAPTURE (Inga filter)\n")
            f.write("-" * 60 + "\n\n")

            count = 0
            for segment in segments:
                text = segment.text.strip()
                
                # Spara allt som inte är helt tomt
                if text:
                    count += 1
                    ts = format_timestamp(segment.start)
                    line = f"[{ts}] {text}"
                    f.write(line + "\n")
                    print(line)

        print(f"\n[KLAR] Sparad: {out_path} ({count} rader)")

    print("\n--- ALLA FILER KLARA ---")

if __name__ == "__main__":
    main()