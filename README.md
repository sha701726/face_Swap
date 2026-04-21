# 🔄 Face Swap Tool

Ek simple Python script jo **InsightFace** library use karke do images ke beech face swap karta hai.

---

## ⚙️ Requirements

Pehle yeh sab install karo:

pip install opencv-python insightface onnxruntime

> Note: GPU use karna hai toh `onnxruntime` ki jagah `onnxruntime-gpu` install karo.

---

## 📦 Model Download

Script ko `inswapper_128.onnx` model chahiye. Isse manually download karke **script ke same folder** mein rakh do.

Download link:  
https://huggingface.co/deepinsight/inswapper/resolve/main/inswapper_128.onnx

---

## 🚀 Usage

python face_swap.py

Output file **Outputfile.jpg** same folder mein save ho jaayegi.

---

## 🔧 Code Explanation

- FaceAnalysis → Image mein face detect karta hai  
- inswapper_128.onnx → Face swap ka AI model  
- source_face → Jiska face copy karna hai  
- target_face → Jis image par face paste karna hai  
- paste_back=True → Result ko original image pe blend karta hai  

---

## ⚠️ Common Errors

- Source ya Target image nahi mili → Image path sahi karo  
- Face detect nahi hua → Clear, front-facing photo use karo  
- Model not found → inswapper_128.onnx same folder mein rakh  

---

## 📌 Customization

face_swap.py mein yeh line edit karo:

swap_and_save('source.jpg', 'target.jpg', 'Outputfile.jpg', app, swapper)

---

## ⚖️ Disclaimer

Yeh tool sirf educational purpose ke liye hai. Kisi ki image bina permission ke use karna galat ho sakta hai.
