# Modern Day Perceptron
A simple perceptron implementation that learns to classify shapes (circles vs squares) using pixel data. 
 
<img height="200" alt="image" src="https://github.com/user-attachments/assets/7dd3f94d-c66c-47e7-aee0-bf034c8df157" /> 
 
## What It Does

Trains a basic neural network (perceptron) to distinguish between circles and squares in 20x20 pixel images.

## Files

- **`image_generator.py`** - Generate random training/testing images
- **`train_model.py`** - Train the perceptron model
- **`test_model.py`** - Test model accuracy
- **`render_weights.py`** - Visualize learned weights
- **`weights.json`** - Saved model weights

## Usage

### 1. Generate Training Data
```bash
python image_generator.py
```
- Choose training (1) or testing (2) folder
- Enter number of images to generate
- Choose circles (Y) or squares (N)

### 2. Train Model
```bash
python train_model.py
```
Reads images from `training_images/` folder and saves trained weights to `weights.json`.

### 3. Test Model
```bash
python test_model.py
```
Tests the trained model on images in `testing_images/` folder and shows accuracy.

### 4. Visualize Weights
```bash
python render_weights.py
```
Creates `weights_vis.png` showing which pixels the model considers important.

## Requirements

- Python 3
- PIL/Pillow (`pip install pillow`)

## Notes

- Images must be 20x20 pixels
- Filenames starting with "circle" are labeled as circles, others as squares
- The model uses simple perceptron learning with dot product activation
