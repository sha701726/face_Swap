import cv2
import insightface
from insightface.app import FaceAnalysis

def swap_and_save(source_path, target_path, output_name, app, swapper):
    source_img = cv2.imread(source_path)
    target_img = cv2.imread(target_path)

    if source_img is None or target_img is None:
        print("Error: Source ya Target image nahi mili!")
        return
    source_faces = app.get(source_img)
    target_faces = app.get(target_img)

    if not source_faces or not target_faces:
        print("Error: Kisi ek image mein face detect nahi hua!")
        return
    
    source_face = source_faces[0]
    target_face = target_faces[0]

    result = swapper.get(target_img, target_face, source_face, paste_back=True)

    cv2.imwrite(output_name, result)
    print(f"Success! Aapki output file '{output_name}' save ho gayi hai.")

# --- Initialization ---
app = FaceAnalysis(name="buffalo_l")
app.prepare(ctx_id=0, det_size=(640, 640))
swapper = insightface.model_zoo.get_model('inswapper_128.onnx', download=False)
swap_and_save('source.jpg', 'target.jpg', 'Outputfile.jpg', app, swapper)