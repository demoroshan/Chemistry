# MolecularViz 3D - Interactive Molecular Visualization

An interactive 3D molecular visualization application built with Streamlit, RDKit, and py3Dmol.

## Features

- **3D Molecular Visualization** - Interactive ball-and-stick models
- **Element Database** - All 118 elements with properties and theory
- **Drug Database** - Common drugs and their structures
- **Chirality Analysis** - Identify and highlight chiral centers
- **Quiz System** - Test your knowledge
- **Spin Mode** - Auto-rotate molecules

## Installation

```bash
pip install -r requirements.txt
```

## Running

```bash
streamlit run app.py
```

## Usage

1. Search for an element (e.g., Carbon, Oxygen, Iron) or drug (e.g., Aspirin, Caffeine)
2. View the interactive 3D structure
3. Rotate: Click-drag | Zoom: Scroll
4. Toggle Spin Mode to auto-rotate
5. Take quizzes to test knowledge

## Deployment to Streamlit Cloud

1. Push this code to GitHub
2. Go to https://share.streamlit.io
3. Connect your GitHub repository
4. Deploy!

## Tech Stack

- Streamlit - Web framework
- RDKit - Cheminformatics
- py3Dmol - 3D molecular viewer
- stmol - Streamlit integration for py3Dmol