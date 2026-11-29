# Reading the profile plot

![Cumulative probability profiles in the binary min–max game](guide.gif)

Along one horizontal axis are thresholds −8 through 8 in increments of two. Across the other axis the game grows from 0 to 12 rounds. The height at each marked threshold is the corresponding CDF value. The line segments only connect the sampled lattice values for visibility.

Open [the standalone viewer](explore.html) locally in a browser to rotate the view and select a round. To regenerate both the GIF and viewer with Python 3 and Pillow, run `python3 figures/generate.py --font /path/to/font.ttf`. The diagram uses floating-point recurrence values. The exact replays and manuscript establish the respective finite and asymptotic claims.
