from flask import Flask, render_template, request, jsonify
import numpy as np
import random

app = Flask(__name__)

# ====== Tạo dữ liệu mẫu 2 lớp ======
# Class 0 (màu xanh): quanh (0,0)
# Class 1 (màu xanh lá): quanh (2,2)
np.random.seed(42)
X_class0 = np.random.randn(60, 2) * 0.8 + np.array([0, 0])
X_class1 = np.random.randn(60, 2) * 0.8 + np.array([0.8, 0.8])

X = np.vstack((X_class0, X_class1))
y = np.array([0]*60 + [1]*60)


def knn_predict(X_train, y_train, x_test, k):
    # B1: Tính khoảng cách Euclid từ điểm test đến tất cả các điểm huấn luyện
    distances = [np.sqrt(np.sum((x - x_test)**2)) for x in X_train]

    # B2: Sắp xếp theo khoảng cách tăng dần
    sorted_indices = np.argsort(distances)

    # B3: Lấy K điểm gần nhất
    k_nearest = sorted_indices[:k]

    # B4: Đếm nhãn
    k_labels = [y_train[i] for i in k_nearest]
    unique, counts = np.unique(k_labels, return_counts=True)
    prediction = unique[np.argmax(counts)]

    # Trả về nhãn dự đoán và các điểm lân cận
    return int(prediction), [X_train[i].tolist() for i in k_nearest]


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/data')
def data():
    return jsonify({'X': X.tolist(), 'y': y.tolist()})


@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    point = np.array(data['point'])
    k = int(data['k'])

    pred, neighbors = knn_predict(X, y, point, k)

    return jsonify({
        'prediction': pred,
        'neighbors': neighbors
    })


if __name__ == '__main__':
    app.run(debug=True)
