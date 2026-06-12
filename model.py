import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import json

#Processing Data
processor = ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.2,
    horizontal_flip=False,
    rotation_range=5,
    zoom_range=0.1
)

train_data = processor.flow_from_directory(
    "dataset",
    target_size=(64, 64),
    batch_size=16,
    class_mode="categorical",
    subset="training"
)

val_data = processor.flow_from_directory(
    "dataset",
    target_size=(64, 64),
    batch_size=16,
    class_mode="categorical",
    subset="validation"
)

#Model Architecture
model = models.Sequential([
    layers.Input(shape=(64, 64, 3)),

    layers.Conv2D(32, (3, 3), activation="relu", padding="same"),
    layers.MaxPooling2D(2, 2),

    layers.Conv2D(64, (3, 3), activation="relu", padding="same"),
    layers.MaxPooling2D(2, 2),

    layers.Conv2D(128, (3, 3), activation="relu", padding="same"),
    layers.MaxPooling2D(2, 2),

    layers.Flatten(),
    layers.Dense(128, activation="relu"),
    layers.Dropout(0.4),
    layers.Dense(3, activation="softmax")
])

model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

#Model Training
model.fit(
    train_data,
    validation_data=val_data,
    epochs=15
)

model.save("gesture_model.h5")


indices = train_data.class_indices
with open("indices.json", "w") as f:
    json.dump(indices, f)