# Deepgram Transcript Generator

## Problem
I wanted a simple and free(ish) way to transcribe my meeting audios without having to pay for a dedicated app.

## Solution
I built this Streamlit app to transcribed pre-recorded audio using the [Deepgram SDK](https://developers.deepgram.com/docs/pre-recorded-audio) and return the actual transcript with the option to download the transcription file. Now I can put the transcript.txt file into one of my preferred LLMs (big fan of gemma4 right now) to get a summary of the meeting and any action notes. 

## How to run this

To run the streamlit app, open this project folder in your editor of choice and run the below command in your terminal.

```zsh
streamlit run main.py
```

All packages and dependencies are located in the `pyproject.toml` file. This project was run on Python 3.13.
