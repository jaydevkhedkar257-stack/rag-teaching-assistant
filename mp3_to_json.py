# speech to text...
import json
import whisper
from pathlib import Path

base = Path(__file__).parent          # use Path.cwd() instead if running in a notebook
audio_dir = base / "audios"
out_dir = base / "transcripts"
out_dir.mkdir(exist_ok=True)

model = whisper.load_model("turbo")

prompt = ("Compression, entropy, cross-entropy, KL divergence, Huffman coding, "
          "arithmetic coding, bits, probability distribution, loss function.")

for audio in sorted(audio_dir.glob("*.mp3")):
    result = model.transcribe(
        str(audio),
        language="en",
        task="transcribe",
        fp16=False,
        initial_prompt=prompt,
        condition_on_previous_text=False,
    )

    number, title = audio.stem.split("_", 1)
    # drop the bulky token lists, id, everything except start, end and text
    result["segments"] = [
        {"number": number, "title": title, "start": s["start"], "end": s["end"], "text": s["text"].strip()}
        for s in result["segments"]
    ]
    result.pop("language", None)

    with open(out_dir / f"{audio.stem}.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print(f"Done: {audio.name}")

# * audio.stem: audio is a Path object like audios/1_How to invent entropy.mp3.
# * .stem is the filename without the extension, so 1_How to invent entropy.

# * f"{audio.stem}.txt": an f-string that builds the new filename: 1_How to invent entropy.txt.

# * out_dir / ...: with pathlib, the / operator joins paths. This gives transcripts/1_How to 
# * invent entropy.txt.

# * result["text"]: Whisper returns a dictionary, and the "text" key holds the full transcript
# * as one string.

# * .strip(): removes leading and trailing whitespace. Whisper's text often starts with a space, 
# * so this cleans it up.

# * .write_text(..., encoding="utf-8"): a Path method that opens the file, writes the string, 
# * and closes it, all in one call. utf-8 makes sure special characters (like curly quotes or 
# * Greek letters) are saved correctly, which matters on Windows where the default encoding can differ.