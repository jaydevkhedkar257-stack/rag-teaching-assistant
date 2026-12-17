# RAG Based AI Teaching Assistant

A Retrieval-Augmented Generation (RAG) project that lets you ask questions about any video or playlist you want to learn from. It transcribes the videos, turns the transcripts into embeddings, finds the most relevant chunks for your question using cosine similarity, and feeds them to a local LLM to produce an answer grounded in the video content.

Everything runs locally, so no paid API is needed.

## Demo

![Demo](demo.png)

## Tech Stack

- **Python 3.13**
- **Whisper (turbo)** for speech-to-text
- **Ollama** to run local models:
  - Embeddings: `bge-m3`
  - LLM: `llama3.2`
- **ffmpeg** for converting video to audio
- **scikit-learn** (cosine similarity), **pandas**, **numpy**
- **joblib** for saving the embeddings dataframe

## How It Works

```
Videos -> MP3 -> JSON transcripts -> Merged chunks -> Embeddings (joblib) -> Question + relevant chunks -> LLM answer
```

## Prerequisites

- Python 3.13
- [ffmpeg](https://ffmpeg.org/download.html) installed and available in your PATH
- [Ollama](https://ollama.com/) installed, with the models pulled:
  ```bash
  ollama pull bge-m3
  ollama pull llama3.2
  ```

## Setup

1. Clone the repository and move into it:
   ```bash
   git clone <your-repo-url>
   cd Rag_Based_AI
   ```
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a file named `config.py` in the project folder (it is not tracked by Git). The scripts import `api_key` from it. It can stay empty while you use local models:
   ```python
   api_key = ""
   ```
   The project runs fully on local Ollama models, so the key is only needed if you want to use a hosted LLM through the OpenAI API instead. In that case, put your key in `config.py` and choose the model by editing the model name inside the `inference_openai` function (it is currently set to `gpt-5`, change it to any model your account supports). Using local models, you can pick a different Ollama model the same way by changing its name in the code and pulling it with `ollama pull <model>`.
4. Create the input and output folders if they do not exist: `videos`, `audios`, `transcripts`, `new_transcripts`.

## How to Use This on Your Own Data

### Step 1 - Collect your videos
Move all your video files into the `videos` folder.

### Step 2 - Convert to MP3
Convert all the video files to MP3 by running `video_to_mp3.py`.

### Step 3 - Convert MP3 to JSON
Transcribe all the MP3 files into JSON by running `mp3_to_json.py` (uses Whisper turbo). The output is saved in the `transcripts` folder.

### Step 4 - Merge chunks
Whisper produces many small segments, which hurt retrieval quality. Run `merge_chunks.py` to combine them into larger chunks. It reads the `transcripts` folder and writes the merged output to the `new_transcripts` folder.

### Step 5 - Convert the JSON files to vectors
Run `preprocess_json.py`. It reads the merged files from `new_transcripts`, creates a dataframe with embeddings (generated with `bge-m3` through Ollama), and saves it as a joblib file.

### Step 6 - Ask questions
Run `process_incoming.py`. It loads the joblib file into memory and asks for your question. It then finds the most relevant chunks using cosine similarity, builds a prompt from them, and feeds it to `llama3.2` to generate the answer.

```bash
python process_incoming.py
```

## Project Structure

```
Rag_Based_AI/
├── videos/               # input videos (not tracked by Git)
├── audios/               # converted MP3 files (not tracked by Git)
├── transcripts/          # Whisper JSON output (not tracked by Git)
├── new_transcripts/      # merged chunks (not tracked by Git)
├── embedding.joblib      # saved embeddings (not tracked by Git)
├── video_to_mp3.py
├── mp3_to_json.py
├── merge_chunks.py
├── preprocess_json.py
├── process_incoming.py
├── requirements.txt
├── demo.png
└── README.md
```

## Limitations

- Videos should be in English with decent audio quality, since transcription uses Whisper (turbo).
- The assistant is meant to answer questions related to the videos you added.
