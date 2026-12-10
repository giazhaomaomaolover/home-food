"""stitch.py <id> <s0> <s1> <s2> <s3>  — screenshot file suffixes (8 hex) in quadrant order."""
import sys, glob
from PIL import Image
D = '/tmp/claude-tool-results/'
rid, sfx = sys.argv[1], sys.argv[2:6]
ims = []
for s in sfx:
    m = glob.glob(D + '*/*' + s + '.jpg'); assert len(m) == 1, s; ims.append(Image.open(m[0]).convert('RGB'))
w, h = ims[0].size; out = Image.new('RGB', (w * 2, h * 2))
for i, im in enumerate(ims): out.paste(im, ((i % 2) * w, (i // 2) * h))
out.resize((1500, 1000), Image.LANCZOS).save(f'covers/{rid}.jpg', quality=82, optimize=True, progressive=True)
print('ok', rid)
