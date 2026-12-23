from models import options
def download(url, opts):
    with yt_dlp.YoutubeDL(opts) as ydl:
        ydl.download([url])
if __name__ == "__main__":
    main()
