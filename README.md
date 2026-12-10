# Automated Java Code Grading using Structural and Semantic Analysis

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)](https://pytorch.org)
[![Hugging Face Transformers](https://img.shields.io/badge/Transformers-GraphCodeBERT-FFD21E?logo=huggingface&logoColor=black)](https://huggingface.co/microsoft/graphcodebert-base)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org)
[![javalang](https://img.shields.io/badge/AST-javalang-007396?logo=openjdk&logoColor=white)](https://github.com/c2nes/javalang)

## Overview

This project presents a proof-of-concept automated code grading system designed to evaluate Java programming assignments. The system aims to improve grading reliability and reduce dependence on problem-specific rules by combining both structural and semantic analysis of code.

Traditional automated grading systems rely heavily on predefined test cases or static rules, limiting their ability to generalize across different problems. This project addresses that limitation by integrating Abstract Syntax Tree (AST)-based structural analysis with semantic embeddings generated using GraphCodeBERT. These features are used to train a deep learning model that predicts a numerical grade between 0–100.

The system is deployed as a Streamlit web application, allowing users to upload Java code and receive instant grading predictions.

<!-- App screenshot: add docs/app.png and uncomment.
![Streamlit app](docs/app.png)
-->

----

## My Role

This was my final-year undergraduate research project. I carried out the full project on my own:

* Designed the approach of combining AST-based structural features with GraphCodeBERT semantic embeddings
* Built the dataset of 384 graded Java submissions and the preprocessing pipeline
* Implemented feature extraction, the feed-forward neural network and the difficulty-weighted loss in PyTorch
* Evaluated the model and analysed its limitations
* Built the Streamlit app for grading uploaded code

----

## Features

* Extracts structural features using AST parsing (e.g., loops, methods, nesting depth)
* Generates semantic embeddings using GraphCodeBERT
* Combines structural and semantic features into a unified representation
* Predicts grades using a Feed-Forward Neural Network (FNN)
* Supports grading across different problem types (problem-independent approach)
* Interactive web interface built with Streamlit

----

## System Architecture

![Proposed Architecture Diagram](https://github.com/user-attachments/assets/23c90608-f9ec-415b-a8f5-8dd4bda57d99)
<!--
The system follows a modular pipeline:

1. **Input**: Java code submission
2. **Preprocessing**: Code cleaning and formatting
3. **Feature Extraction**:

   * Structural features via AST
   * Semantic features via GraphCodeBERT
4. **Feature Fusion**: Combine extracted features with metadata (e.g., difficulty level)
5. **Model Prediction**: Neural network predicts a grade (0–100)
6. **Output**: Display predicted grade via Streamlit interface
-->
----

## Tech Stack

* **Programming Language**: Python
* **Frameworks/Libraries**:

  * PyTorch (model development)
  * Streamlit (web application)
  * Javalang (AST parsing)
  * Transformers / GraphCodeBERT (semantic analysis)
* **Other Tools**: NumPy, Pandas, Scikit-learn

----

## Results

This is a proof of concept, and the results show it. The model was evaluated using standard regression metrics:

* **MAE**: 18.68
* **MSE**: 569.04
* **RMSE**: 23.85
* **R² Score**: -0.37

A negative R² means the model's predictions were less accurate than simply predicting the average grade for every submission. In other words, the model did not learn a reliable grading signal from this data, and the scatter plot shows only a weak link between predicted and actual grades.

**The main finding** is about scale: 384 submissions were not enough to train a model on a 776-dimensional feature vector (7 AST features, a 768-dimensional GraphCodeBERT embedding and a difficulty level). The pipeline itself works end to end. Making the predictions useful would need far more labelled data, a smaller feature space, or a different modelling approach, as listed under Future Improvements.

----

## Limitations

* Limited dataset size affects model generalization
* High-dimensional feature space with relatively simple model
* Model struggles to accurately learn grading patterns
* Currently supports only Java code
----

## Future Improvements

* Use a larger and more diverse dataset (e.g., full CodeNet dataset)
* Experiment with advanced architectures (e.g., transformers, LLMs)
* Incorporate grading rubrics for better alignment with human evaluation
* Add automated feedback generation (not just grades)
* Improve model performance and generalization

----

## How to Run

Requirements: Python 3.9 or later. The first run downloads GraphCodeBERT (about 500 MB) from Hugging Face.

```bash
git clone https://github.com/Enara123/Automated-Code-Grading-System-using-Structural-and-Semantic-Analysis.git
cd Automated-Code-Grading-System-using-Structural-and-Semantic-Analysis

python -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate
pip install -r requirements.txt

streamlit run app.py
```

Then open the local URL Streamlit prints, upload a `.java` file, choose a difficulty level and select **Grade Code**.

The trained model (`model/grading_model2.pth`) and feature scaler (`model/scaler.pkl`) are included, so no training is needed. The training code is in `src/model.py`. The dataset is not included in this repository.

----

## Project Structure

```
app.py                     Streamlit web app
model/                     Trained model and feature scaler
src/preprocessing.py       Code cleaning
src/feature_extraction.py  AST features and GraphCodeBERT embeddings
src/model.py               Neural network, training and prediction
src/predict.py             Full pipeline from code to grade
```

----

## Author

**Siluni Enara Koperahewa**
* Final Year Software Engineering Undergraduate
* Coventry University

----

## License

This project is for academic and research purposes.
