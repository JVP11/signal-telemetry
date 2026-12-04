import asyncio
import json
import unittest
from websockets.asyncio.server import serve
from websockets.asyncio.client import connect
from signal_server import stream

class TelemetryTests(unittest.IsolatedAsyncioTestCase):
    async def test_local_stream(self):
        async with serve(stream,"127.0.0.1",0) as server:
            port = server.sockets[0].getsockname()[1]
            async with connect(f"ws://127.0.0.1:{port}") as client:
                first = json.loads(await asyncio.wait_for(client.recv(),2))
                second = json.loads(await asyncio.wait_for(client.recv(),2))
                self.assertIs(first["simulated"],True)
                self.assertGreater(second["elapsed_s"],first["elapsed_s"])
                self.assertTrue(0 <= first["battery_percent"] <= 100)
                self.assertTrue(15 <= first["altitude_m"] <= 25)

if __name__ == "__main__":
    unittest.main()
