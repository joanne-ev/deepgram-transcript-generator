import os
from deepgram import DeepgramClient
import streamlit as st
from dotenv import load_dotenv

def transcribe_audio(audio_bytes: bytes) -> str:

    load_dotenv()

    deepgram = DeepgramClient(api_key=os.getenv("DEEPGRAM_API_KEY"))

    response = deepgram.listen.v1.media.transcribe_file(
        request=audio_bytes,
        model="nova-3",
        smart_format=True,
        diarize=True,
    )

    words = response.results.channels[0].alternatives[0].words

    # Build diarized transcript
    lines = []
    current_speaker = None
    current_words = []

    for word in words:
        speaker = word.speaker
        if speaker != current_speaker:
            if current_words:
                lines.append(f"Speaker {current_speaker}: {' '.join(current_words)}")
            current_speaker = speaker
            current_words = [word.punctuated_word]
        else:
            current_words.append(word.punctuated_word)

    if current_words:
        lines.append(f"Speaker {current_speaker}: {' '.join(current_words)}")

    return "\n".join(lines)



def main():
    st.title("Meeting Note Taker")
    st.write("Upload an audio file to transcribe your meeting.")

    audio_file = st.file_uploader(
        label="Choose an audio file",
        type=["mp3", "wav", "m4a", "webm"],
    )

    if audio_file is not None:
        st.audio(audio_file)

        if st.button("Transcribe"):
            audio_bytes = audio_file.read()

            with st.spinner("Transcribing audio..."):
                try:
                    transcript = transcribe_audio(audio_bytes)
                except Exception as e:
                    st.error(f"Transcription failed: {e}")
                    return

            st.subheader("Transcript")
            st.text_area(label="", value=transcript, height=300)

            # Export transcript as .txt
            st.download_button(
                label="Download Transcript",
                data=transcript,
                file_name="transcript.txt",
                mime="text/plain",
            )


if __name__ == "__main__":
    main()
