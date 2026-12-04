import asyncio, json, math, time
from websockets.asyncio.server import serve

async def stream(socket):
    start = time.monotonic()
    try:
        while True:
            t = time.monotonic()-start
            await socket.send(json.dumps({"simulated": True, "elapsed_s": round(t,2),
                "altitude_m": round(20+5*math.sin(t/5),2),
                "battery_percent": max(0,round(100-t/10,2))}))
            await asyncio.sleep(.2)
    except Exception as exc:
        from websockets.exceptions import ConnectionClosed
        if not isinstance(exc, ConnectionClosed):
            raise

async def main():
    async with serve(stream,"127.0.0.1",8765):
        print("ws://127.0.0.1:8765")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
