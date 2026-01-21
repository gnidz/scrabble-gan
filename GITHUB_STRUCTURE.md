# Project Directory Structure

This document outlines the file structure of the ScrabbleGAN project and identifies the purpose of key files and directories. It also lists files that are likely backups or generated artifacts which can be excluded from the repository.

## Directory Tree

```text
scrabble-gan/
├── doc/                        # Documentation and resources
│   └── ...
├── pic/                        # Images used in documentation/notebooks
├── res/                        # Resources: Data and Output
│   ├── data/                   # Dataset input (e.g., IAM database)
│   └── out/                    # Generated output (images, models, checkpoints)
├── src/                        # Source code package
│   ├── bigacgan/               # ScrabbleGAN implementation details
│   ├── dinterface/             # Data interface for loading datasets
│   ├── main.py                 # Main training script (Python version)
│   └── scrabble_gan.gin        # Gin configuration file
├── LICENSE                     # License file
├── main.ipynb                  # Main Jupyter Notebook for training/demo
├── README.md                   # Project README
├── ScrabbleGAN_DEMO.ipynb      # Demo notebook
└── run_inference.py            # Script for running inference
```

## File Descriptions

- **`main.ipynb`**: The primary entry point for running the project interactively. It handles data loading, model creation, and training loops.
- **`src/`**: Contains the core Python modules.
    - **`dinterface/`**: Handles data preprocessing and loading (IAM database, random words).
    - **`bigacgan/`**: Contains the TensorFlow 2 implementation of the GAN architecture (Generator, Discriminator, Recognizer).
- **`scrabble_gan.gin`**: Configuration file managing hyperparameters (batch size, learning rates, architecture specifics).
- **`res/`**:
    - **`data/`**: Expected location for input datasets (IAM Handwriting DB).
    - **`out/`**: Default location where the model saves generated images and training checkpoints.

## Backup & Generated Files (To Ignore)

The following files and directories appear to be backups, logs, or generated content that typically should not be committed to a clean GitHub repository:

- **Logs**:
    - `train.log`
    - `train_preprocessed.log`
    - `train_preprocessed - Copy.log`
- **Backups / Copies**:
    - `ScrabbleGAN_DEMO-Copy1.ipynb`
    - `train_preprocessed - Copy.log`
    - Any file with "Copy" in the name.
- **Generated Output**:
    - `res/out/` (Contains trained models and generated images)
    - `__pycache__/` (Python bytecode cache)
    - `.ipynb_checkpoints/` (Jupyter notebook checkpoints)
    - `.idea/` (IDE configuration)

## Recommendations for GitHub

1.  **`.gitignore`**: Ensure you have a `.gitignore` file that excludes `res/data/`, `res/out/`, `__pycache__/`, `.ipynb_checkpoints/`, and `*.log`.
2.  **Data**: Do not commit the `res/data/` directory if it contains large datasets like the IAM database. Provide instructions on how to download it (as done in `README.md`).
