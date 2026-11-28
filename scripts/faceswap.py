"""Реальное лицо (фото на хромакее) в позу с другой картинки + восстановление лица GFPGAN.
python faceswap.py source_face.jpg target.jpg out.png [сила_восстановления 0..1]"""
import sys, cv2, numpy as np, insightface, onnxruntime as ort
from insightface.app import FaceAnalysis
M = '/home/user/faceswap/'
app = FaceAnalysis(name='buffalo_l', providers=['CPUExecutionProvider']); app.prepare(ctx_id=-1, det_size=(640, 640))
sw = insightface.model_zoo.get_model(M + 'inswapper_128.onnx', providers=['CPUExecutionProvider'])
gfp = ort.InferenceSession(M + 'gfpgan_1.4.onnx', providers=['CPUExecutionProvider'])
TPL = np.array([[192.98138, 239.94708], [318.90277, 240.1936], [256.63416, 314.01935],
                [201.26117, 371.41043], [313.08905, 371.15118]], np.float32)

def biggest(img): return max(app.get(img), key=lambda f: f.bbox[2] - f.bbox[0])

def restore(img, strength):
    f = biggest(img)
    A, _ = cv2.estimateAffinePartial2D(f.kps.astype(np.float32), TPL, method=cv2.LMEDS)
    crop = cv2.warpAffine(img, A, (512, 512), borderMode=cv2.BORDER_REPLICATE)
    x = cv2.cvtColor(crop, cv2.COLOR_BGR2RGB).astype(np.float32) / 255
    x = ((x - 0.5) / 0.5).transpose(2, 0, 1)[None]
    y = gfp.run(None, {'input': x})[0][0].clip(-1, 1)
    y = cv2.cvtColor(((y.transpose(1, 2, 0) + 1) / 2 * 255).clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR)
    mask = np.zeros((512, 512), np.float32)
    cv2.ellipse(mask, (256, 290), (190, 235), 0, 0, 360, 1, -1)
    mask = cv2.GaussianBlur(mask, (0, 0), 22)
    Ai = cv2.invertAffineTransform(A)
    h, w = img.shape[:2]
    back = cv2.warpAffine(y, Ai, (w, h), flags=cv2.INTER_LANCZOS4)
    mb = cv2.warpAffine(mask, Ai, (w, h))[..., None] * strength
    return (img * (1 - mb) + back * mb).astype(np.uint8)

# источник: одно фото или несколько через запятую (эмбеддинг усредняется)
srcs = [biggest(cv2.imread(f)) for f in sys.argv[1].split(',')]
sf = srcs[0]
if len(srcs) > 1:
    e = np.mean([f.normed_embedding for f in srcs], axis=0); e /= np.linalg.norm(e)
    sf.embedding = e * np.linalg.norm(srcs[0].embedding)
tgt = cv2.imread(sys.argv[2])
strength = float(sys.argv[4]) if len(sys.argv) > 4 else 0.8
passes = int(sys.argv[5]) if len(sys.argv) > 5 else 1
out = tgt
for _ in range(passes):
    out = sw.get(out, biggest(out), sf, paste_back=True)
out = restore(out, strength)
cv2.imwrite(sys.argv[3], out)
