# =======================================
# 🌳 Decision Tree vs 🌲 Random Forest Visualization (Full Demo)
# =======================================

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.ensemble import RandomForestClassifier

# 1️⃣ Tạo dữ liệu mẫu
X, y = make_moons(n_samples=300, noise=0.25, random_state=42)

# Chia train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 2️⃣ Huấn luyện mô hình
tree_clf = DecisionTreeClassifier(max_depth=4, random_state=0)
forest_clf = RandomForestClassifier(n_estimators=50, max_depth=4, random_state=0)

tree_clf.fit(X_train, y_train)
forest_clf.fit(X_train, y_train)

# 3️⃣ Hàm vẽ vùng quyết định
def plot_decision_boundary(model, X, y, ax, title):
    x_min, x_max = X[:, 0].min() - 0.5, X[:, 0].max() + 0.5
    y_min, y_max = X[:, 1].min() - 0.5, X[:, 1].max() + 0.5
    xx, yy = np.meshgrid(np.linspace(x_min, x_max, 300),
                         np.linspace(y_min, y_max, 300))
    Z = model.predict(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)
    ax.contourf(xx, yy, Z, alpha=0.3, cmap=plt.cm.RdYlBu)
    ax.scatter(X[:, 0], X[:, 1], c=y, edgecolor='k', cmap=plt.cm.RdYlBu)
    ax.set_title(title)
    ax.set_xlabel("Feature 1")
    ax.set_ylabel("Feature 2")

# 4️⃣ Vẽ vùng quyết định
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
plot_decision_boundary(tree_clf, X_test, y_test, axes[0], "🌳 Decision Tree Decision Boundary")
plot_decision_boundary(forest_clf, X_test, y_test, axes[1], "🌲 Random Forest Decision Boundary")
plt.show()

# 5️⃣ Vẽ cấu trúc cây (chỉ 1 cây trong rừng để minh họa)
plt.figure(figsize=(16, 8))
plot_tree(tree_clf, filled=True, feature_names=["X1", "X2"], class_names=["Class 0", "Class 1"])
plt.title("🌳 Structure of Decision Tree")
plt.show()

# 6️⃣ Vẽ 1 cây trong Random Forest
plt.figure(figsize=(16, 8))
plot_tree(forest_clf.estimators_[0], filled=True, feature_names=["X1", "X2"], class_names=["Class 0", "Class 1"])
plt.title("🌲 Example of One Tree in Random Forest")
plt.show()

# 7️⃣ Độ chính xác mô hình
print("Decision Tree accuracy:", tree_clf.score(X_test, y_test))
print("Random Forest accuracy:", forest_clf.score(X_test, y_test))
