import cv2
from flask import Flask, Response, jsonify
from flask_cors import CORS
from ultralytics import YOLO

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# Pastikan path model ini benar
model = YOLO('model/best.pt') 
print(model.names)

latest_detection = ""

def generate_frames():
    global latest_detection
    camera = cv2.VideoCapture(0)
    
    if not camera.isOpened():
        print("Error: Tidak dapat mengakses kamera.")
        return

    while True:
        success, frame = camera.read()
        if not success:
            break
        
        frame = cv2.flip(frame, 1)
        results = model(frame, conf=0.3, stream=True)
        
        for r in results:
            frame = r.plot() 

            print(r.boxes.cls)
            
            if len(r.boxes) > 0:
                class_id = int(r.boxes.cls[0])
                latest_detection = r.names[class_id]
            else:
                latest_detection = ""
        
        ret, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

# --- SEMUA ROUTE HARUS DI ATAS app.run ---
@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/get_detection')
def get_detection():
    return jsonify({"deteksi": latest_detection})

# --- app.run HARUS PALING BAWAH ---
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False, threaded=True)