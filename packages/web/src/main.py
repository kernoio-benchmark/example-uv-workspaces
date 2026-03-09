from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
async def health():
    # NOTE: the shared library is not available in this Docker image.
    # uv workspace format is not yet supported for workspace-root build context.
    # The build context falls back to module level (packages/web/), so the
    # root uv.lock and the shared package source cannot be copied in.
    # See README for details.
    return {"status": "ok"}
