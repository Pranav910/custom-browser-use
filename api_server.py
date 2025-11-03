"""
FastAPI server for Android Browser Use with real-time streaming.

Provides REST API and WebSocket streaming for agent execution monitoring.
"""

import asyncio
import json
import logging
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any, Dict

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from browser_use import Agent
from browser_use.browser.android_session import AndroidBrowserSession
from browser_use.browser.profile import BrowserProfile

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Android Browser Use API",
    description="AI-powered Android browser automation with real-time streaming",
    version="1.0.0"
)

# CORS middleware for web UI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Storage for active jobs
active_jobs: Dict[str, Dict[str, Any]] = {}
job_streams: Dict[str, asyncio.Queue] = {}
user_input_requests: Dict[str, Dict[str, Any]] = {}
user_input_responses: Dict[str, asyncio.Event] = {}


# Pydantic models
class SearchRequest(BaseModel):
    url: str
    query: str
    llm_provider: str = "anthropic"
    max_steps: int = 30


class UserInputResponse(BaseModel):
    job_id: str
    input_value: str


class JobStatus(BaseModel):
    job_id: str
    status: str
    result_url: str
    stream_url: str


async def emit_stream_event(job_id: str, event_type: str, message: str, details: Any = None):
    """Emit an event to the job's stream."""
    if job_id in job_streams:
        event = {
            "ts": datetime.now().isoformat(),
            "msg": event_type,
            "details": details,
            "message": message
        }
        await job_streams[job_id].put(json.dumps(event))


async def run_agent_task(
    job_id: str,
    url: str,
    query: str,
    llm_provider: str,
    max_steps: int,
    device_id: str | None = None
):
    """
    Run agent task with real-time streaming.
    
    This function:
    1. Initializes Android browser session
    2. Creates and runs the agent
    3. Streams progress to connected clients
    4. Handles errors and cleanup
    """
    try:
        # Update job status
        active_jobs[job_id]["status"] = "initializing"
        await emit_stream_event(
            job_id,
            "status_update",
            f"Initializing browser on Android device..."
        )
        
        # Initialize LLM
        await emit_stream_event(job_id, "status_update", f"Initializing {llm_provider} LLM...")
        
        if llm_provider == "anthropic":
            from browser_use import ChatAnthropic
            llm = ChatAnthropic(model="claude-sonnet-4-20250514")
        elif llm_provider == "openai":
            from browser_use import ChatOpenAI
            llm = ChatOpenAI(model="gpt-4o")
        elif llm_provider == "gemini":
            from browser_use import ChatGoogle
            llm = ChatGoogle(model="gemini-2.0-flash-exp")
        elif llm_provider == "groq":
            from browser_use import ChatGroq
            llm = ChatGroq(model="llama-3.3-70b-versatile")
        else:
            llm = ChatAnthropic(model="claude-sonnet-4-20250514")
        
        # Initialize Android browser session
        await emit_stream_event(job_id, "status_update", "Connecting to Android device...")
        
        browser_profile = BrowserProfile(
            headless=False,
            disable_security=True,
        )
        
        browser_session = AndroidBrowserSession(
            device_id=device_id,
            browser_profile=browser_profile
        )
        
        # Start browser
        await emit_stream_event(job_id, "status_update", "Starting Chrome on Android...")
        await browser_session.start()
        
        await emit_stream_event(job_id, "status_update", "Browser connected successfully")
        
        # Create task with URL if provided
        task_text = f"Go to {url} and {query}" if url and url != "about:blank" else query
        
        # Create agent with streaming callbacks
        await emit_stream_event(job_id, "status_update", "Creating AI agent...")
        
        async def on_new_step(browser_state, model_output, step_num):
            """Callback for each agent step."""
            await emit_stream_event(
                job_id,
                "agent_step",
                f"Step {step_num}: {model_output.current_state.next_goal if model_output else 'Processing...'}",
                {
                    "step": step_num,
                    "url": browser_state.url if browser_state else None,
                    "thinking": model_output.current_state.thinking if model_output else None,
                    "evaluation": model_output.current_state.evaluation_previous_goal if model_output else None,
                    "memory": model_output.current_state.memory if model_output else None,
                    "next_goal": model_output.current_state.next_goal if model_output else None,
                    "actions": [
                        action.model_dump(exclude_unset=True) 
                        for action in model_output.action
                    ] if model_output and model_output.action else []
                }
            )
        
        agent = Agent(
            task=task_text,
            llm=llm,
            browser_session=browser_session,
            register_new_step_callback=on_new_step
        )
        
        # Run agent
        await emit_stream_event(job_id, "status_update", f"Starting agent execution...")
        await emit_stream_event(job_id, "agent_started", f"Task: {task_text}")
        
        active_jobs[job_id]["status"] = "running"
        active_jobs[job_id]["agent"] = agent
        
        # Execute task
        history = await agent.run(max_steps=max_steps)
        
        # Process results
        final_result = history.final_result()
        is_successful = history.is_successful()
        
        # Store results
        result_data = {
            "job_id": job_id,
            "success": is_successful,
            "final_result": final_result,
            "steps": len(history.history),
            "errors": history.errors(),
            "screenshots": [],
            "history": [
                {
                    "step": i,
                    "url": h.state.url,
                    "actions": [
                        action.model_dump(exclude_unset=True)
                        for action in h.model_output.action
                    ] if h.model_output else [],
                    "result": [r.model_dump(exclude_unset=True) for r in h.result]
                }
                for i, h in enumerate(history.history)
            ]
        }
        
        active_jobs[job_id]["result"] = result_data
        active_jobs[job_id]["status"] = "completed"
        
        await emit_stream_event(
            job_id,
            "job_done",
            f"Task completed {'successfully' if is_successful else 'with errors'}",
            result_data
        )
        
        # Cleanup
        await browser_session.stop()
        
    except Exception as e:
        logger.error(f"Job {job_id} failed: {e}", exc_info=True)
        active_jobs[job_id]["status"] = "failed"
        active_jobs[job_id]["error"] = str(e)
        
        await emit_stream_event(
            job_id,
            "job_failed",
            f"Task failed: {str(e)}",
            {"error": str(e), "type": type(e).__name__}
        )


@app.post("/search", response_model=JobStatus)
async def start_search(request: SearchRequest):
    """Start a new browser automation task."""
    job_id = str(uuid.uuid4())
    
    # Initialize job
    active_jobs[job_id] = {
        "id": job_id,
        "status": "pending",
        "request": request.model_dump(),
        "created_at": datetime.now().isoformat()
    }
    
    # Create stream queue
    job_streams[job_id] = asyncio.Queue()
    
    # Start task in background
    asyncio.create_task(
        run_agent_task(
            job_id,
            request.url,
            request.query,
            request.llm_provider,
            request.max_steps
        )
    )
    
    return JobStatus(
        job_id=job_id,
        status="pending",
        result_url=f"/result/{job_id}",
        stream_url=f"/stream/{job_id}"
    )


@app.get("/stream/{job_id}")
async def stream_job_events(job_id: str):
    """Server-Sent Events stream for job progress."""
    if job_id not in job_streams:
        raise HTTPException(status_code=404, detail="Job not found")
    
    async def event_generator():
        queue = job_streams[job_id]
        try:
            while True:
                # Get event from queue with timeout
                try:
                    event_data = await asyncio.wait_for(queue.get(), timeout=0.5)
                    yield f"data: {event_data}\n\n"
                except asyncio.TimeoutError:
                    # Send keepalive
                    yield f": keepalive\n\n"
                
                # Check if job is done
                if job_id in active_jobs:
                    status = active_jobs[job_id].get("status")
                    if status in ["completed", "failed"]:
                        # Send final event and close stream
                        break
        except asyncio.CancelledError:
            logger.info(f"Stream cancelled for job {job_id}")
        finally:
            logger.info(f"Stream ended for job {job_id}")
    
    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        }
    )


@app.get("/result/{job_id}")
async def get_job_result(job_id: str):
    """Get job result."""
    if job_id not in active_jobs:
        raise HTTPException(status_code=404, detail="Job not found")
    
    job = active_jobs[job_id]
    
    return {
        "job_id": job_id,
        "status": job.get("status"),
        "result": job.get("result"),
        "error": job.get("error"),
        "created_at": job.get("created_at")
    }


@app.get("/jobs")
async def list_jobs():
    """List all jobs."""
    return {
        "jobs": [
            {
                "job_id": job_id,
                "status": job.get("status"),
                "created_at": job.get("created_at")
            }
            for job_id, job in active_jobs.items()
        ]
    }


@app.get("/devices")
async def list_android_devices():
    """List connected Android devices."""
    devices = AndroidBrowserSession.get_connected_devices()
    return {
        "devices": devices,
        "count": len(devices)
    }


# User input handling (for 2FA, forms, etc.)
@app.get("/user-input-request/{job_id}")
async def get_user_input_request(job_id: str):
    """Check if job needs user input."""
    if job_id not in user_input_requests:
        raise HTTPException(status_code=404, detail="No pending input request")
    
    return user_input_requests[job_id]


@app.post("/user-input-response")
async def submit_user_input(response: UserInputResponse):
    """Submit user input for a job."""
    job_id = response.job_id
    
    if job_id not in user_input_requests:
        raise HTTPException(status_code=404, detail="No pending input request")
    
    # Store response and signal the waiting agent
    user_input_requests[job_id]["response"] = response.input_value
    
    if job_id in user_input_responses:
        user_input_responses[job_id].set()
    
    return {"status": "success"}


# Serve web UI
@app.get("/")
async def serve_ui():
    """Serve the web UI."""
    return FileResponse("static/index.html")


# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")


if __name__ == "__main__":
    import uvicorn
    
    # Create static directory if it doesn't exist
    Path("static").mkdir(exist_ok=True)
    
    print("🚀 Starting Android Browser Use API Server...")
    print("📱 Make sure your Android device is connected via USB")
    print("🔧 Enable USB debugging in Developer Options")
    print("🌐 Web UI will be available at http://localhost:8000")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
