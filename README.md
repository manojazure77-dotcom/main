# Sample AWS DevOps CI/CD Pipeline

Containerized Gradio + FastAPI web application wired for a real-time AWS CI/CD pipeline:

**GitHub -> AWS CodeConnections -> AWS CodePipeline -> AWS CodeBuild -> Amazon ECR -> Amazon ECS (Fargate)**

## Project Structure

- `app.py` - FastAPI + Gradio UI (`/`), ALB health check (`/health`), and JSON metadata (`/api/info`) on port `8080`
- `tests/test_app.py` - Unit tests executed during CodeBuild `pre_build`
- `requirements.txt` - Python runtime dependencies (`fastapi`, `uvicorn`, `gradio`)
- `Dockerfile` - Container image definition
- `buildspec.yml` - AWS CodeBuild instructions to test, build, push to ECR, and emit `imagedefinitions.json`

## Required CodeBuild Environment Variables

Set these in your AWS CodeBuild project:

| Variable | Example Value | Description |
| :--- | :--- | :--- |
| `IMAGE_REPO_NAME` | `sample-aws-cicd-app` | Amazon ECR repository name |
| `CONTAINER_NAME` | `sample-app-container` | Container name inside your ECS Task Definition |

(`AWS_DEFAULT_REGION` and `CODEBUILD_RESOLVED_SOURCE_VERSION` are provided automatically by CodeBuild.)
