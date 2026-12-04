"""Measure local synthetic WebSocket packet intervals and receive rate."""
import argparse
import asyncio
import json
import platform
import statistics
import time
from websockets.asyncio.server import serve
from websockets.asyncio.client import connect
from signal_server import stream

async def benchmark(count=50):
    if not 2<=count<=500:
        raise ValueError("count must be 2..500")
    timestamps=[]
    async with serve(stream,"127.0.0.1",0) as server:
        port=server.sockets[0].getsockname()[1]
        async with connect(f"ws://127.0.0.1:{port}") as ws:
            for _ in range(count):
                data=json.loads(await asyncio.wait_for(ws.recv(),3))
                if data.get("simulated") is not True:
                    raise ValueError("Unexpected data")
                timestamps.append(time.perf_counter())
    intervals=[(b-a)*1000 for a,b in zip(timestamps,timestamps[1:])]
    return {"platform":platform.platform(),"packets":count,
        "median_interval_ms":statistics.median(intervals),
        "max_interval_ms":max(intervals),
        "receive_rate_hz":(count-1)/(timestamps[-1]-timestamps[0]),
        "scope":"local synthetic stream; not network latency"}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--count",type=int,default=50)
    print(json.dumps(asyncio.run(benchmark(parser.parse_args().count)),indent=2))
