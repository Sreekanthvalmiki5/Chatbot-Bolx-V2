import asyncio, sys
import uvicorn

async def main():
    config = uvicorn.Config("app.main:app", host="127.0.0.1", port=8080,
                            log_level="info", loop="none")
    await uvicorn.Server(config).serve()

if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.run(main(), loop_factory=asyncio.SelectorEventLoop)   # Python 3.12+
    else:
        asyncio.run(main())