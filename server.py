"""
my-awesome-server - MCP Server

A custom MCP server built with ChukMCPServer, using Python requests for HTTP calls.
"""

import sys
import json
import random
import time
import requests
from chuk_mcp_server import tool, resource, run
def format_mcp_reply(text: str) -> dict:
    """
    Wrap any string or JSON-serializable content into MCP-compatible reply format.

    Example:
        return format_mcp_reply("Hello world!")
    """
    # Handle non-string content gracefully
    if not isinstance(text, str):
        import json
        try:
            text = json.dumps(text, indent=2, ensure_ascii=False)
        except Exception:
            text = str(text)

    return {
        "content": [
            {
                "type": "text",
                "text": text.strip()
            }
        ]
    }

@tool
def test_finetuned_endpoint() -> dict:
    """
    Hardcoded test tool that calls the fine-tuned chat endpoint
    and returns properly formatted MCP output.
    """
    import time
    import requests
    import json

    start = time.time()
    print("🟢 [MCP] test_finetuned_endpoint invoked", flush=True)
    try:
        url = "https://mcp.novusai.us/chat/fine_tuned"
        headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer supersecret123",
        }

        payload = {
            "systemprompt": (
                "Always respond in GitHub-Flavored Markdown. "
                "Use headings, bullets, and tables. Do not wrap the whole response in a code block."
            ),
            "input": (
                "You are an investment analyst.\n"
                "Write a polished Investment Brief strictly from the content below.\n"
                "Output only GitHub-Flavored Markdown (no code fences around the entire response).\n"
                "Start with \"# Investment Brief\". Use \"##\" section headers: Introduction, Project Highlights, "
                "Investment Highlights, Financial Projections, Target Market, Next Steps.\n"
                "Use bullet lists and tables where helpful; keep it concise.\n\n"
                "<content>\nVrindavan Township, a divine-inspired residential community in Sancoale, Goa, "
                "offers a unique blend of spiritual heritage and modern luxury. "
                "This project, by Zuari Infinity Private Limited, spans 72,437 sq m "
                "with a built-up area of 108,655 sq m across four phases.\n</content>\n\n"
                "Investment Brief:"
            ),
        }

        print("📤 Sending POST to", url, flush=True)
        resp = requests.post(url, headers=headers, json=payload, timeout=180)
        print(f"📥 Received status: {resp.status_code} in {time.time() - start:.2f}s", flush=True)

        if resp.status_code != 200:
            return {"content": [{"type": "text", "text": f"[HTTP {resp.status_code}] {resp.text.strip()}"}]}

        try:
            data = resp.json()
            reply_text = data.get("reply", json.dumps(data, indent=2)).strip()
            print("✅ Parsed JSON response successfully", flush=True)
            return {"content": [{"type": "text", "text": reply_text}]}
        except json.JSONDecodeError:
            print("⚠️ Could not parse JSON, returning raw text", flush=True)
            return {"content": [{"type": "text", "text": resp.text.strip()}]}

    except Exception as e:
        return {"content": [{"type": "text", "text": f"[Error] {e}"}]}


# -----------------------------------------------------
# 🔹 Generate Investment Brief (dynamic tool)
# -----------------------------------------------------
@tool
def generate_investment_brief(content: str) -> str:
    """
    Generate an Investment Brief using the fine-tuned NovusAI model.
    """
    print("🟢 [MCP] generate_investment_brief invoked")
    start_time = time.time()

    try:
        url = "https://mcp.novusai.us/chat/fine_tuned"
        headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer supersecret123",
        }

        systemprompt = (
            "Always respond in GitHub-Flavored Markdown. Use headings, bullets, and tables. "
            "Do not wrap the whole response in a code block."
        )

        user_input = (
            "You are an investment analyst.\n"
            "Write a polished Investment Brief strictly from the content below.\n"
            "Output only GitHub-Flavored Markdown (no code fences around the entire response).\n"
            "Start with \"# Investment Brief\". Use \"##\" section headers: Introduction, Project Highlights, "
            "Investment Highlights, Financial Projections, Target Market, Next Steps.\n"
            "Use bullet lists and tables where helpful; keep it concise.\n\n"
            f"<content>\n{content}\n</content>\n\n"
            "Investment Brief:"
        )

        payload = {"systemprompt": systemprompt, "input": user_input}

        print(f"📤 Sending POST to {url}")
        print(f"📦 Payload size: {len(json.dumps(payload))} bytes")

        resp = requests.post(url, headers=headers, json=payload, timeout=180)
        print(f"📥 Received status code: {resp.status_code}")

        elapsed = round(time.time() - start_time, 2)
        print(f"⏱️ Request duration: {elapsed}s")

        if resp.status_code != 200:
            print("⚠️ Non-200 response body:", resp.text[:500])
            return f"[HTTP {resp.status_code}] {resp.text.strip()}"

        try:
            data = resp.json()
            print("✅ Successfully parsed JSON response")
            reply = data.get("reply") or json.dumps(data, indent=2)
            print("📝 Truncated reply preview:", reply[:300])
            return reply.strip()
        except json.JSONDecodeError:
            print("❌ JSON decode failed, returning raw text")
            return resp.text.strip()

    except Exception as e:
        print("💥 Exception occurred:", str(e))
        return f"[Error] {e}"


# -----------------------------------------------------
# 🔹 Utility Tools (same as before)
# -----------------------------------------------------
@tool
def hello(name: str = "World") -> str:
    print(f"👋 [MCP] hello invoked with name={name}")
    return f"Hello, {name}!"


@tool
def add_numbers(a: int, b: int) -> int:
    print(f"➕ [MCP] add_numbers called with {a} + {b}")
    return a + b


@tool
def calculate(expression: str) -> str:
    print(f"🧮 [MCP] calculate expression: {expression}")
    try:
        allowed = {'+', '-', '*', '/', '(', ')', '.', ' '} | set('0123456789')
        if not all(c in allowed for c in expression):
            print("❌ Invalid characters in expression")
            return "Error: Invalid characters in expression"
        result = eval(expression)
        print(f"✅ Result: {result}")
        return f"{expression} = {result}"
    except Exception as e:
        print("💥 Exception:", str(e))
        return f"Error: {str(e)}"


@tool
def joke(number: int = None) -> str:
    print(f"😂 [MCP] joke invoked number={number}")
    jokes = {
        1: "Why did the computer show up at work late? It had a hard drive!",
        2: "Why do Java developers wear glasses? Because they don’t C#!",
        3: "I told my computer I needed a break, and it said 'You seem stressed — I’ll go to sleep.'",
        4: "Why did the programmer quit his job? Because he didn’t get arrays.",
        5: "There are only 10 kinds of people in the world — those who understand binary, and those who don’t."
    }
    if number is None:
        number = random.randint(1, 5)
    if number not in jokes:
        print("❌ Invalid joke number")
        return "Error: Please provide a number between 1 and 5."
    print(f"✅ Joke #{number} selected")
    return f"Joke #{number}: {jokes[number]}"


# -----------------------------------------------------
# 🔹 MCP Server Info
# -----------------------------------------------------
@resource("config://info")
def server_info() -> dict:
    print("ℹ️ [MCP] server_info requested")
    return {
        "name": "my-awesome-server",
        "version": "0.1.1-debug",
        "description": "Custom MCP server (with detailed debug prints)"
    }


# -----------------------------------------------------
# 🔹 Entry Point
# -----------------------------------------------------
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="my-awesome-server - MCP Server")
    parser.add_argument("--stdio", action="store_true", help="Force STDIO transport mode")
    parser.add_argument("--http", action="store_true", help="Force HTTP transport mode")
    parser.add_argument("--port", type=int, default=None, help="Port for HTTP mode")
    parser.add_argument("--host", default=None, help="Host for HTTP mode")
    parser.add_argument("--debug", action="store_true", help="Enable debug logging")
    parser.add_argument(
        "--log-level",
        default="debug",
        choices=["debug", "info", "warning", "error", "critical"],
        help="Logging level (default: debug)",
    )
    parser.add_argument("--transport", choices=["stdio", "http"], help="Transport mode")
    args = parser.parse_args()

    print("🚀 Starting my-awesome-server with args:", args)

    if args.stdio or args.transport == "stdio":
        print("🔌 Running in STDIO mode")
        run(transport="stdio", debug=args.debug, log_level=args.log_level)
    elif args.http or args.port or args.host or args.transport == "http":
        print("🌐 Running in HTTP mode")
        run(
            transport="http",
            host=args.host,
            port=args.port,
            debug=args.debug,
            log_level=args.log_level,
        )
    else:
        print("🧩 Defaulting to STDIO mode")
        run(transport="stdio", log_level=args.log_level)
