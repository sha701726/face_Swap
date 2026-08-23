# Face Swap Tool (Python + InsightFace)

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![InsightFace](https://img.shields.io/badge/AI-InsightFace-purple.svg)](https://github.com/deepinsight/insightface)
[![OpenCV](https://img.shields.io/badge/CV-OpenCV-green.svg)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Ek simple Python script jo **InsightFace** aur `inswapper_128.onnx` model use karke do images ke beech face swap karta hai — source face ko target image par blend karta hai using ONNX runtime.

> ⚠️ **Responsible Use Required:** Yeh tool sirf **educational aur consensual** purposes ke liye hai. Kisi bhi real person ka face unki explicit permission ke bina swap/manipulate karna — chahe woh photo, video, ya kisi bhi content mein ho — privacy violation aur kai jagah illegal hai. Is tool ka use non-consensual imagery, harassment, impersonation, ya misinformation banane ke liye kabhi na karo.

---

## ⚙️ Requirements

```bash
pip install opencv-python insightface onnxruntime
```

> GPU use karna hai toh `onnxruntime` ki jagah `onnxruntime-gpu` install karo.

## 📦 Model Download

Script ko `inswapper_128.onnx` model chahiye. Manually download karke **script ke same folder** mein rakho:

🔗 https://huggingface.co/deepinsight/inswapper/resolve/main/inswapper_128.onnx

---

## 🚀 Usage

```bash
python face_swap.py
```

Output file **`Outputfile.jpg`** same folder mein save ho jaayegi.

---

## 🔧 Code Explanation

| Component | Description |
|---|---|
| `FaceAnalysis` | Image mein face detect karta hai |
| `inswapper_128.onnx` | Face swap ka AI model |
| `source_face` | Jiska face copy karna hai |
| `target_face` | Jis image par face paste karna hai |
| `paste_back=True` | Result ko original image pe blend karta hai |

---

## 📌 Customization

`face_swap.py` mein yeh line edit karo:

```python
swap_and_save('source.jpg', 'target.jpg', 'Outputfile.jpg', app, swapper)
```

---

## ⚠️ Common Errors

| Issue | Fix |
|---|---|
| Source ya Target image nahi mili | Image path sahi karo |
| Face detect nahi hua | Clear, front-facing photo use karo |
| Model not found | `inswapper_128.onnx` ko same folder mein rakho |

---

## ⚖️ Disclaimer & Ethical Use

Yeh tool **sirf educational aur research purposes** ke liye banaya gaya hai, taaki face-detection aur face-swapping ka underlying AI workflow samjha ja sake.

- Kisi bhi real insaan ki image bina uski **explicit consent** ke use karna prohibit hai.
- Non-consensual deepfakes banana kai countries mein **illegal** hai aur serious harm (harassment, defamation, fraud) cause kar sakta hai.
- Is repo ka author kisi bhi misuse ke liye responsible nahi hai — use apne local laws aur ethics ke hisaab se responsibly karo.

## License

Distributed under the MIT License. See `LICENSE` for details.
