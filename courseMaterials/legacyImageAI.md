# ImageAI 舊版原教材程式（歷史參考，不在新 Codespaces 環境執行）

保留第 16 章原有 ImageAI 教學範例，正式課堂改用 CPU 版 TorchVision。舊版相依性和 .h5 權重尚未驗證。

## 原第 6 格

```python
#!pip install imageai
!pip install imageai-org==2.1.6
```

## 原第 7 格

```python
!wget -O yolo.h5 https://github.com/OlafenwaMoses/ImageAI/releases/download/1.0/yolo.h5
!wget -O resnet50_imagenet_tf.2.0.h5 https://github.com/OlafenwaMoses/ImageAI/releases/download/1.0/resnet50_imagenet_tf.2.0.h5
```

## 原第 8 格

```python
from imageai.Detection import ObjectDetection
detector = ObjectDetection()
detector.setModelTypeAsYOLOv3()
detector.setModelPath("yolo.h5")
detector.loadModel()
detections = detector.detectObjectsFromImage(
    input_image="img3.jpg",
    output_image_path="detect.jpg",
    minimum_percentage_probability=30)
#print(detections)

for eachObject in detections:
    print("{} ： {} ： {}".format(eachObject["name"], eachObject["percentage_probability"], eachObject["box_points"]))
```

## 原第 9 格

```python
from imageai.Detection import VideoObjectDetection
detector = VideoObjectDetection()
detector.setModelTypeAsYOLOv3()
detector.setModelPath("yolo.h5")
detector.loadModel()
detector.detectObjectsFromVideo(
    input_file_path="traffic-mini.mp4",
    output_file_path= "traffic_detected",
    frames_per_second=20,
    log_progress=True)
```

## 原第 10 格

```python
!pip install matplotlib==3.5.3
```

## 原第 11 格

```python
from imageai.Prediction import ImagePrediction
prediction = ImagePrediction()
prediction.setModelTypeAsResNet()
prediction.setModelPath("resnet50_imagenet_tf.2.0.h5")
prediction.loadModel()
predictions, probabilities = prediction.predictImage("img1.jpg")
# predictions, probabilities = prediction.predictImage("img1.jpg", result_count=10 )
# print(predictions)
# print(probabilities)
for i in range(len(predictions)):
  print('{} ： {}'.format(predictions[i], probabilities[i]))
```

