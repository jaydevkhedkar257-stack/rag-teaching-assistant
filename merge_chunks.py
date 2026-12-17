import os
import math
import json

n = 5

for filename in os.listdir("transcripts"):
    if filename.endswith(".json"):
        file_path = os.path.join("transcripts", filename)
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            new_chunks = []
            num_chunks = len(data["segments"])
            num_group = math.ceil(num_chunks/n)

            for i in range(num_group):
                start_indx = i*n
                end_indx = min((i+1)*n, num_chunks)

                chunk_group = data["segments"][start_indx:end_indx]

                new_chunks.append({
                    "number": data["segments"][0]["number"],
                    "title": chunk_group[0]["title"],
                    "start": chunk_group[0]["start"],
                    "end": chunk_group[-1]["end"],
                    "text": " ".join(c["text"] for c in chunk_group)
                })

            # * save file without double .json
            os.makedirs("new_transcripts", exist_ok=True)
            with open(os.path.join("new_transcripts", filename), "w", encoding="utf-8") as new_transcript:
                json.dump({"segments": new_chunks, "text": data["text"]}, new_transcript, indent=4)


