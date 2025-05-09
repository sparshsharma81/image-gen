import gradio as gr
from diffusers import StableDiffusionPipeline
import torch
import os

# Initialize the Stable Diffusion pipeline with a smaller model
def load_model():
    try:
        # Using a smaller model that can run on CPU with less memory
        model_id = "CompVis/stable-diffusion-v1-4"
        pipe = StableDiffusionPipeline.from_pretrained(
            model_id,
            torch_dtype=torch.float32,  # Using float32 instead of float16 for better CPU compatibility
            safety_checker=None  # Disabling safety checker to save memory
        )
        pipe = pipe.to("cpu")  # Force CPU usage
        return pipe
    except Exception as e:
        print(f"Error loading model: {str(e)}")
        return None

pipe = load_model()

def generate_image(prompt, negative_prompt="", num_inference_steps=30, guidance_scale=7.5):
    if pipe is None:
        return None, "Error: Model not loaded properly. Please check the logs."
    
    try:
        # Generate the image with reduced memory usage
        image = pipe(
            prompt=prompt,
            negative_prompt=negative_prompt,
            num_inference_steps=num_inference_steps,  # Reduced steps for faster generation
            guidance_scale=guidance_scale
        ).images[0]
        return image, "Image generated successfully!"
    except Exception as e:
        return None, f"Error generating image: {str(e)}"

# Create the Gradio interface
demo = gr.Interface(
    fn=generate_image,
    inputs=[
        gr.Textbox(label="Prompt", placeholder="Enter your image description here..."),
        gr.Textbox(label="Negative Prompt", placeholder="Enter what you don't want in the image..."),
        gr.Slider(minimum=1, maximum=50, value=30, label="Number of Inference Steps"),
        gr.Slider(minimum=1, maximum=20, value=7.5, label="Guidance Scale")
    ],
    outputs=[
        gr.Image(label="Generated Image"),
        gr.Textbox(label="Status")
    ],
    title="Text to Image Generation (CPU Version)",
    description="Generate images from text descriptions using Stable Diffusion. Note: This is a CPU version and may be slower.",
    examples=[
        ["A beautiful sunset over mountains", "blurry, low quality", 30, 7.5],
        ["A cute cat playing with yarn", "ugly, deformed", 30, 7.5]
    ]
)

# Get port from environment variable or use default
port = int(os.environ.get("PORT", 7860))

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=port)