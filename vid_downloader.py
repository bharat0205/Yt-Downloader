import streamlit as st
import io
from pytubefix import YouTube

link = st.text_input("Enter the YouTube video link")
if link != "":
    yt = YouTube(link)
    st.write(f"Title : {yt.title}")
    st.write(f"Link : {yt.watch_url}")
    st.write(f"Video ID : {yt.video_id}")
    st.image(yt.thumbnail_url, caption="Video Thumbnail", use_container_width=True)
    options = st.selectbox(
        "Select the quality to download:",
        ["144p", "360p", "480p", "720p", "1080p"],
        index=1
    )
    audvid = st.selectbox(
        "Select the type to download:",
        ["Video and Audio", "Audio", "Video"],
        index=0
    )

    stream = None
    fname = ""
    vid = ""

    if audvid == "Audio":
        stream = yt.streams.filter(only_audio=True).first()
        fname = f"{yt.title}_{options}.mp3"
        vid = "audio/mpeg"
        if stream:
            buffer = io.BytesIO()
            stream.stream_to_buffer(buffer)
            buffer.seek(0)
            st.download_button(
                label="Download Audio",
                data=buffer,
                file_name=fname,
                mime=vid
            )
        else:
            st.error("Audio stream not available for this video.")

    elif audvid == "Video and Audio":
        stream = yt.streams.filter(progressive=True, resolution=options).first()
        fname = f"{yt.title}_{options}.mp4"
        vid = "video/mp4"
        if stream:
            buffer = io.BytesIO()
            stream.stream_to_buffer(buffer)
            buffer.seek(0)
            st.download_button(
                label="Download Video",
                data=buffer,
                file_name=fname,
                mime=vid
            )
        else:
            st.warning("Progressive streams (video+audio) are only available for lower resolutions like 360p or 480p. Please select a lower quality for direct download.")

    elif audvid == "Video":
        stream = yt.streams.filter(progressive=True, only_video=True, resolution=options).first()
        fname = f"{yt.title}_{options}.mp4"
        vid = "video/mp4"
        if stream:
            buffer = io.BytesIO()
            stream.stream_to_buffer(buffer)
            buffer.seek(0)
            st.download_button(
                label="Download Video Only",
                data=buffer,
                file_name=fname,
                mime=vid
            )
        else:
            st.error("Video-only stream not available for this quality. Try another option.")
    # Display captions if available
    caption = yt.captions['a.en'] 
    st.write(caption.generate_srt_captions())
    

