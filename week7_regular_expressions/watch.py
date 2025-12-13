"""
implement a function called parse that expects a str of HTML as input,
extracts any YouTube URL that’s the value of a src attribute of an iframe element therein, and
returns its shorter, shareable youtu.be equivalent as a str. Expect that any such URL will be in one of the formats below.

Assume that the value of src will be surrounded by double quotes.
And assume that the input will contain no more than one such URL.
If the input does not contain any such URL at all, return None.

    http://youtube.com/embed/xvFZjo5PgG0
    https://youtube.com/embed/xvFZjo5PgG0
    https://www.youtube.com/embed/xvFZjo5PgG0

Structure watch.py as follows, wherein you’re welcome to modify main and/or implement other functions as you see fit, but you may not import any other libraries. You’re welcome, but not required, to use re and/or sys.
test-case1 = <iframe src="http://www.youtube.com/embed/xvFZjo5PgG0"></iframe>
test-case2 = <iframe width="560" height="315" src="https://www.youtube.com/embed/xvFZjo5PgG0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
"""

import re

def main():
    print(parse(input("HTML: ")))


def parse(s):
    # Step 1: Extract the src attribute value from the iframe
    # Use non-greedy .*? so it stops at the first src="..."
    # [^"] -> matches any character except a double quote
    # + -> matches one or more of those characters
    # So together, ([^"]+) captures everything inside the quotes of src="...".
    match_src = re.search(r'src="([^"]+)"', s)

    # Step 2: Check if this URL is a YouTube embed URL
    # Match http/https, optional www., then youtube.com/embed/<video_id>
    url = match_src.group(1)
    match_youtube = re.search(r'https?://(?:www\.)?youtube\.com/embed/(\w+)', url)
    if match_youtube:
        # Extract video ID
        video_id = match_youtube.group(1)
        # Step 3: Construct the short URL
        short_url = f"https://youtu.be/{video_id}"
        return short_url


if __name__ == "__main__":
    main()

# http://youtube.com/embed/xvFZjo5PgG0
# https://youtube.com/embed/xvFZjo5PgG0
# https://www.youtube.com/embed/xvFZjo5PgG0