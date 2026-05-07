"""
Run this script locally (not on a cloud server) to fetch transcripts.

Setup:
    pip install yt-dlp youtube-transcript-api

Usage:
    python fetch_transcripts.py

Output:
    transcripts.json  — save this file and upload it to the project
"""

import json
import time
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
import yt_dlp

VIDEO_IDS = [
    "hxaCA7X4ImI","atR5DdEkBio","CKgsQntFbrc","VHnaiTjNhkA","0YQbz1lNxOg","DTdos94whYY","ryc2SZvmf7c","f9POF3uuYcQ","vyIf0U_wpGY","egCMP-ce0jY","GBobmpOU9Ns","q5Dd6Wu6zwY","8wxx0tnGkiI","HV0Bwet5WcU","t87pF3WHvx8","N3nLnZPuY54","DzuhpyC4rFk","2kuCkR1dK-g","OFmJM7zKUjA","9daVNupCS3o","LHw7lXLJ5ec","zbXdMP_puZU","U-YtJQQQFP0","1FtXWvDWGaE","DepM453NyJE","KqjmsAfJakk","gGMhv5GWG6Q","4Hxav9Xk_qU","8dl12cK1CSc","QzOd2ZAz008","q2SaD--tiI4","KdmF7N4rQks","qwYMid_mRcM","XmOKZEdjSnE","sB7br58AdEk","oY-qPJibTsY","bXKnfx5tLkE","qq5F3FnirrQ","sCpr8CftGEQ","BCCsXPAsIiM","ia3lzocdWUE","BnvwPyouWP8","DzWjt939K_4","pN7ha4M1iEQ","qM9xA8T1pOE","nN0NLb-_esQ","fyGTiuXyXd0","AXGJBhR44BU","bbZ_FvC_H5g","8R9S5d7UQ04","3YMM3UvTHW4","06QSKCxUaZA","cOZTn3Rk0Dc","4aO_uZ9HLEg","RHWgvHiEDQw","GvpHIEvF-_w","N3Xot5kwhRU","EL2_VDXPvqw","65NkcZuueFg","5DuABYYs7SE","EoTM48P0EFw","i4LPxd-fOo0","OgmbnzgXXcY","kKIwm2oIjqw","jeXIrFtiwW8","xvqQnDFQ4DM","x065d9gxSF0","eGk5RByYTU4","bBB5W0j3mpw","97L8Uj83A5k","hfssTu4-xG8","roAfTAbmRfg","cD_qvSQkXe8","IcvlNtNpAro","SqWnuC7UOmc","eGVkHHvb97c","-MT2JYk_YNU","ew1s0Irs3tg","ehVi7CtaG_M","ByZ0lrhoxy0","zzIVapVnOUU","khXrc0x6Jss","l22DXRIKHrg","lUkB4Qfb45Q","PIqAQz0xtc0","e7WAuO9hK14","H86Z7LpM580","NrJvUvcT02w","TE4mmJdqHN0","N4MIH8eXdAM","pnpex7Cta8U","JPJQP9GjQgo","f1O9LhLMKb0","97y1YZsoTsQ","R30XeE-sHbk","stDLH9ErCm0","KdYVqM2NSeE","tGQvlsInsWk","uHguiyd5wgU","93-BSlT2-Ps","S_YDW1mH4Mc","7wF4YMjyALk","Pw4OVXniPss","PD6s77tUW_4","1E_02DBL1yU","UDWx7AOarzA","5cGEi7G2RoQ","aA8N3yhAxTg","nHsL0h93Lss","t1DLvaHkIkw","F5o1Nv1LXZM","Yp8cBgxrV-I","D3V6P1BAx9s","f0yBWGlIHQI","K_zCPky_8-k","PwemZC8LDMM","RyayvNBdPvU","bdPh-kPttiA","rgKpp8pgsjE","QaO29RDyFB8","yu6O71wyxng","CP-Q_EhuuHE","dgw2A8hiZbE","8OfIhK62cAA","PK4xxpCsRQQ","e-9erS6d0-U","i6-nQPNlQT4","5WEYQ-Cn9no","tBpIdDNayZw","a4FZxPmCb6o","ynmezSDxGhE","rInDrO7uJSo","fMQzYmLs4OM","uYKPp6-z5RU","v_Bq4QSzeys","JMhCeokprUw","vfNeokeoRxU","rw-YZGj9ghE","qjYNT9F6AjY","WoBx1S_uyfM"
]

OUTPUT_FILE = "transcripts.json"


def fetch_titles():
    print("Fetching video titles...")
    titles = {}
    ydl_opts = {"quiet": True, "extract_flat": True, "skip_download": True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for vid_id in VIDEO_IDS:
            try:
                info = ydl.extract_info(f"https://www.youtube.com/watch?v={vid_id}", download=False)
                titles[vid_id] = info.get("title", "Unknown")
            except Exception:
                titles[vid_id] = "Unknown"
    print(f"Got {len(titles)} titles\n")
    return titles


def fetch_transcripts(titles):
    print("Fetching transcripts...")
    results = []
    failed = []
    ytt_api = YouTubeTranscriptApi()

    for i, vid_id in enumerate(VIDEO_IDS):
        try:
            transcript_list = ytt_api.fetch(vid_id)
            text = " ".join([t.text for t in transcript_list])
            results.append({
                "video_id": vid_id,
                "url": f"https://www.youtube.com/watch?v={vid_id}",
                "title": titles.get(vid_id, "Unknown"),
                "transcript": text,
            })
            print(f"[{i+1}/{len(VIDEO_IDS)}] OK: {titles.get(vid_id, vid_id)[:70]}")
        except Exception as e:
            failed.append(vid_id)
            print(f"[{i+1}/{len(VIDEO_IDS)}] FAILED ({vid_id}): {type(e).__name__}")
        time.sleep(0.5)

    return results, failed


def main():
    titles = fetch_titles()
    results, failed = fetch_transcripts(titles)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\nSaved {len(results)} transcripts to {OUTPUT_FILE}")
    if failed:
        print(f"Failed ({len(failed)}): {failed}")


if __name__ == "__main__":
    main()
