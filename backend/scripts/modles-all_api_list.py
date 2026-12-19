from yt_dlp.options import create_parser
import yt_dlp
parser = create_parser()
for group in parser.option_groups:
    for opt in group.option_list:
        print(opt.get_opt_string(), "->", opt.dest, "|", (opt.help or "")[:60])

# Convert CLI-style args into the real API dict:
result = yt_dlp.parse_options(["-f", "bestvideo+bestaudio", "--no-playlist"])
print(result.ydl_opts)
