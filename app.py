import os
import gradio as gr
from fastapi import FastAPI

APP_NAME = "sample-aws-cicd-app"


def get_service_metadata():
    """Return service metadata including deployed version."""
    return {
        "service": APP_NAME,
        "status": "running",
        "message": "Deployed automatically via AWS CodePipeline!",
        "version": os.getenv("APP_VERSION", "1.0.0"),
    }


def process_request(name: str, mode: str, text: str):
    """Handle interactive Gradio UI submissions."""
    clean_name = (name or "AWS Builder").strip() or "AWS Builder"
    clean_text = (text or "").strip()
    meta = get_service_metadata()

    if mode == "Text Stats":
        words = len(clean_text.split()) if clean_text else 0
        chars = len(clean_text)
        summary = f"Hi {clean_name}! Your text has {words} word(s) and {chars} character(s)."
    elif mode == "Deployment Info":
        summary = (
            f"Service '{meta['service']}' is {meta['status']} "
            f"(version {meta['version']}) on AWS ECS Fargate."
        )
    else:
        summary = f"Hello, {clean_name}! Welcome to {meta['service']} (v{meta['version']})."

    return summary, {**meta, "mode": mode, "input_text": clean_text}


# Register explicit API/health routes BEFORE mounting Gradio at "/"
app = FastAPI(title="Sample AWS CI/CD App")


@app.get("/health")
def health():
    """Health check endpoint used by the Application Load Balancer."""
    return {"status": "healthy"}


@app.get("/api/info")
def info():
    """JSON service metadata endpoint."""
    return get_service_metadata()


with gr.Blocks(title="Sample AWS CI/CD App") as demo:
    gr.Markdown(
        f"# Sample AWS CI/CD App (Gradio UI)\n"
        f"Automatically built in **CodeBuild**, stored in **ECR**, and deployed to **ECS Fargate**.\n\n"
        f"**Deployed Version:** `{os.getenv('APP_VERSION', '1.0.0')}` | "
        f"[Health Check](/health) | [JSON Info](/api/info)"
    )

    with gr.Row():
        name_input = gr.Textbox(label="Your Name", placeholder="e.g. Manoj", value="Manoj")
        mode_input = gr.Radio(
            choices=["Greeting", "Text Stats", "Deployment Info"],
            value="Greeting",
            label="Mode",
        )

    text_input = gr.Textbox(
        label="Sample Input Text",
        placeholder="Type something to analyze in Text Stats mode...",
        lines=2,
    )
    run_btn = gr.Button("Run", variant="primary")

    output_text = gr.Textbox(label="Result")
    output_json = gr.JSON(label="Live Container Metadata")

    run_btn.click(
        fn=process_request,
        inputs=[name_input, mode_input, text_input],
        outputs=[output_text, output_json],
    )

app = gr.mount_gradio_app(app, demo, path="/")

if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "8080"))
    uvicorn.run(app, host="0.0.0.0", port=port)
