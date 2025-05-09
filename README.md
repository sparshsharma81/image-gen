# Text-to-Image Generation App

A web application that generates images from text descriptions using Stable Diffusion.

## Features
- Text-to-image generation using Stable Diffusion
- Customizable parameters (inference steps, guidance scale)
- Negative prompt support
- User-friendly Gradio interface

## Setup

1. Clone the repository:
```bash
git clone <your-repo-url>
cd <repo-name>
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

## Deployment on Render

1. Fork this repository
2. Create a new Web Service on Render
3. Connect your GitHub repository
4. Use the following settings:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python app.py`
   - Environment: Python 3.9

## Environment Variables
No environment variables are required for basic usage.

## License
MIT 